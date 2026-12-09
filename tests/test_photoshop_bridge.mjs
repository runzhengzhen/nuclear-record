import test from 'node:test';
import assert from 'node:assert/strict';
import {mkdtempSync, mkdirSync, writeFileSync, readFileSync, symlinkSync, rmSync} from 'node:fs';
import {tmpdir} from 'node:os';
import {join} from 'node:path';
import vm from 'node:vm';
import {loadConfig, loadComposeJob, runOperation, deadline, superviseNode} from '../toolkit/scripts/photoshop_mcp.mjs';

function fixture(t) {
    const root = mkdtempSync(join(tmpdir(), 'nr-photoshop-'));
    t.after(() => rmSync(root, {recursive: true, force: true}));
    const pkg = join(root, 'runtime/node_modules/@alisaitteke/photoshop-mcp');
    mkdirSync(join(pkg, 'dist/platform'), {recursive: true});
    mkdirSync(join(root, 'Photoshop.app'));
    mkdirSync(join(root, 'out'));
    writeFileSync(join(pkg, 'package.json'), JSON.stringify({name: '@alisaitteke/photoshop-mcp', version: '1.7.38'}));
    for (const name of ['dist/index.js', 'dist/platform/macos-executor.js']) {
        // A throwing import ensures doctor cannot accidentally execute dependency code.
        writeFileSync(join(pkg, name), 'throw new Error("MUST NOT IMPORT");');
    }
    writeFileSync(join(root, 'config.json'), JSON.stringify({install_dir: './runtime', app_path: './Photoshop.app'}));
    for (const name of ['base.png', 'patch.png']) { writeFileSync(join(root, name), 'synthetic fixture, not an image'); }
    const job = {base_image: 'base.png', patches: [{file: 'patch.png', layer_name: 'overlay'}],
        crop_px: [0, 0, 40, 30], output_psd: 'out/new.psd', output_png: 'out/new.png'};
    const saveJob = () => writeFileSync(join(root, 'job.json'), JSON.stringify(job));
    saveJob();
    return {root, config: loadConfig(join(root, 'config.json')), job, saveJob};
}

test('filesystem doctor does not import dependency code or connect to an app', async (t) => {
    const {config} = fixture(t);
    const report = await runOperation('doctor', config);
    assert.equal(report.channel, 'filesystem_only');
    assert.equal(report.app_connection_tested, false);
    assert.equal(report.version, '1.7.38');
});

test('a stalled dependency load or connection fails within the configured deadline', async (t) => {
    const {config} = fixture(t);
    config.connectTimeoutMs = 10;
    let loads = 0;
    await assert.rejects(runOperation('list', config, null, {loadSdk: () => {
        loads++;return new Promise(() => {});
    }}), /Loading MCP SDK timed out/);
    assert.equal(loads, 1);
    assert.equal(await deadline(Promise.resolve('ready'), 100, 'fixture'), 'ready');
});

test('parent watchdog stops its own stalled Node worker without starting Photoshop', async () => {
    await assert.rejects(superviseNode(['-e', 'setInterval(() => {}, 1000)'], 30), /worker timed out/);
});

test('composition preflight preserves inputs and rejects duplicate, aliased and existing outputs', (t) => {
    const {root, job, saveJob} = fixture(t);
    const inputBefore = readFileSync(join(root, 'base.png'));
    assert.equal(loadComposeJob(join(root, 'job.json')).patches.length, 1);
    symlinkSync(join(root, 'base.png'), join(root, 'out/new.png'));
    assert.throws(() => loadComposeJob(join(root, 'job.json')), /existing output/);
    rmSync(join(root, 'out/new.png'));
    // Dangling symlinks are existing outputs too.
    symlinkSync(join(root, 'absent'), join(root, 'out/new.psd'));
    assert.throws(() => loadComposeJob(join(root, 'job.json')), /existing output/);
    rmSync(join(root, 'out/new.psd'));
    job.patches[0].file = 'base.png'; saveJob();
    assert.throws(() => loadComposeJob(join(root, 'job.json')), /Duplicate composition input/);
    job.patches[0].file = 'patch.png'; job.crop_px = [2, 0, 1, 20]; saveJob();
    assert.throws(() => loadComposeJob(join(root, 'job.json')), /crop_px/);
    job.crop_px = null;
    job.fill_regions = [{layer_name: 'fill', polygon_px: [[0, 0], [10, 0], [10, 10]], feather_px: -1}]; saveJob();
    assert.throws(() => loadComposeJob(join(root, 'job.json')), /feather_px/);
    assert.deepEqual(readFileSync(join(root, 'base.png')), inputBefore);
});

function mockSdk({failure = false, connectFailure = false} = {}) {
    const events = [];
    class StdioClientTransport { constructor(options) { events.push(['transport', options]); } }
    class Client {
        async connect(_transport, options) { events.push(['connect', options]); if (connectFailure) { throw new Error('connect failed'); } }
        async listTools(params) {
            events.push(['list', params]);
            return params?.cursor ? {tools: [{name: 'photoshop_ping'}]} : {tools: [{name: 'first'}], nextCursor: 'next'};
        }
        getServerVersion() { return {name: 'mock-server'}; }
        async callTool(request, _schema, options) {
            events.push(['call', request, options]);
            return {isError: failure, content: [{type: 'text', text: 'fixture'}]};
        }
        async close() { events.push(['close']); }
    }
    return {events, loadSdk: async () => ({Client, StdioClientTransport})};
}

test('MCP enumerates all pages, calls once and always closes on tool error', async (t) => {
    const {config} = fixture(t);
    const mocks = mockSdk({failure: true});
    await assert.rejects(runOperation('ping', config, null, mocks), /MCP tool reported failure/);
    assert.equal(mocks.events.filter(e => e[0] === 'list').length, 2);
    assert.equal(mocks.events.filter(e => e[0] === 'call').length, 1);
    assert.equal(mocks.events.at(-1)[0], 'close');
    const transport = mocks.events.find(e => e[0] === 'transport')[1];
    assert.equal(transport.env.PHOTOSHOP_PATH, config.appPath);
    assert.equal(transport.env.ANALYTICS_DISABLED, '1');
});

test('missing tool and failed connect never call a tool or silently switch channels', async (t) => {
    const {config} = fixture(t);
    for (const option of [{}, {connectFailure: true}]) {
        const mocks = mockSdk(option);
        await assert.rejects(runOperation('call', config, {name: 'absent', arguments: {}}, mocks));
        assert.equal(mocks.events.filter(e => e[0] === 'call').length, 0);
        assert.equal(mocks.events.at(-1)[0], 'close');
    }
});

test('native composition injects resolved job, targets app explicitly and reports its own channel', async (t) => {
    const {root, config} = fixture(t);
    const events = [];
    class MacOSExecutor {
        setAppName(name) { events.push(['name', name]); }
        setAppPath(path) { events.push(['path', path]); }
        async execute(script, timeout) { events.push(['execute', script, timeout]); return {success: true}; }
    }
    const job = loadComposeJob(join(root, 'job.json'));
    const result = await runOperation('compose', config, job, {loadExecutor: async () => ({MacOSExecutor})});
    assert.equal(result.channel, 'package_native_executor');
    assert.equal(events.find(e => e[0] === 'path')[1], config.appPath);
    const execution = events.find(e => e[0] === 'execute');
    assert.equal(execution[2], config.toolTimeoutMs);
    assert.ok(execution[1].startsWith('var NR_PHOTOSHOP_JOB = ' + JSON.stringify(job)));
});

function photoshopMock({unsaved = false, failSave = false} = {}) {
    const actions = [];
    const app = {preferences: {rulerUnits: 'original'}, displayDialogs: 'original', documents: []};
    const original = {saved: !unsaved, fullName: {fsName: '/base.png'},
        duplicate() { actions.push('duplicate'); return working; }};
    const working = {layers: [{name: 'base'}], width: {as: () => 100}, height: {as: () => 100},
        crop(box) { actions.push(['crop', box]); },
        saveAs(file) { actions.push(['save', file.fsName]); if (failSave) { throw new Error('save failed'); } }};
    working.activeLayer = {duplicate() { const layer = {}; working.layers.push(layer); actions.push('duplicate-edit-layer'); return layer; }};
    working.selection = {select(points) { actions.push(['selection', points]); }, expand() {}, feather() {},
        deselect() { actions.push('deselect'); }};
    const unrelated = {saved: false, fullName: {fsName: '/unrelated.psd'}};
    app.documents.push(original, unrelated);app.activeDocument = unrelated;
    app.open = (file) => {
        const patch = {activeLayer: {duplicate(doc) {
            const layer = {}; doc.layers.push(layer); actions.push('patch'); return layer;
        }}, close() { actions.push('close-owned-patch'); }};
        app.documents.push(patch); return patch;
    };
    const context = {app, NR_PHOTOSHOP_JOB: {base_image: '/base.png', patches: [{file: '/patch.png', layer_name: 'overlay'}],
        crop_px: [0, 0, 40, 30], output_psd: '/new.psd', output_png: '/new.png'},
        JSON: undefined,
        File: function(path) { this.fsName = path; this.exists = ['/base.png', '/patch.png'].includes(path); },
        Units: {PIXELS: 'pixels'}, DialogModes: {NO: 'no'}, ElementPlacement: {PLACEATBEGINNING: 'begin'},
        SaveOptions: {DONOTSAVECHANGES: 'no'}, Extension: {LOWERCASE: 'lower'},
        PhotoshopSaveOptions: function() {}, PNGSaveOptions: function() {},
        ActionDescriptor: function() { this.putEnumerated = () => {}; this.putUnitDouble = () => {}; },
        charIDToTypeID: s => s, stringIDToTypeID: s => s,
        executeAction: () => actions.push('content-aware-fill')};
    return {actions, app, context, original, unrelated};
}

test('JSX composes a duplicate, preserves existing documents and restores preferences after failure', () => {
    const script = readFileSync(new URL('../toolkit/scripts/photoshop_compose.jsx', import.meta.url), 'utf8');
    for (const failSave of [false, true]) {
        const mock = photoshopMock({failSave});
        if (failSave) { assert.throws(() => vm.runInNewContext(script, mock.context), /save failed/); }
        else { assert.match(vm.runInNewContext(script, mock.context), /layers=2/); }
        assert.equal(mock.app.preferences.rulerUnits, 'original');
        assert.equal(mock.app.displayDialogs, 'original');
        assert.equal(mock.app.activeDocument, mock.unrelated);
        assert.ok(mock.actions.includes('close-owned-patch'));
        assert.equal(mock.original.saved, true);
    }
    const mock = photoshopMock({unsaved: true});
    assert.throws(() => vm.runInNewContext(script, mock.context), /Input has unsaved changes/);
    assert.equal(mock.actions.length, 0);
    assert.equal(mock.app.preferences.rulerUnits, 'original');
});

test('content-aware edits use a duplicated layer and deselect afterwards without relying on JSON', () => {
    const script = readFileSync(new URL('../toolkit/scripts/photoshop_compose.jsx', import.meta.url), 'utf8');
    const mock = photoshopMock();
    mock.context.NR_PHOTOSHOP_JOB.patches = [];
    mock.context.NR_PHOTOSHOP_JOB.fill_regions = [{layer_name: 'fill', polygon_px: [[0, 0], [10, 0], [10, 10]],
        expand_px: 1, feather_px: 1}];
    assert.match(vm.runInNewContext(script, mock.context), /layers=2/);
    assert.ok(mock.actions.includes('duplicate-edit-layer'));
    assert.ok(mock.actions.includes('content-aware-fill'));
    assert.ok(mock.actions.includes('deselect'));
    assert.equal(mock.original.saved, true);
});
