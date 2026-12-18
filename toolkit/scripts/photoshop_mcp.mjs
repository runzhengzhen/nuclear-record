#!/usr/bin/env node
// Adapted from the local Photoshop MCP client, verifier and MacOSExecutor bridge.
// No dependency import, server launch or Photoshop operation occurs on import.
import {readFileSync, realpathSync, statSync, lstatSync} from 'node:fs';
import {resolve, dirname, basename, extname, join} from 'node:path';
import {createRequire} from 'node:module';
import {pathToFileURL, fileURLToPath} from 'node:url';
import {spawn} from 'node:child_process';

const HERE = dirname(fileURLToPath(import.meta.url));
const PACKAGE = '@alisaitteke/photoshop-mcp';

function json(path) { return JSON.parse(readFileSync(path, 'utf8')); }
function integer(value, fallback) {
    const result = value === undefined ? fallback : value;
    if (!Number.isInteger(result) || result < 1 || result > 600000) {
        throw new Error('Timeout must be an integer between 1 and 600000 ms');
    }
    return result;
}
function regularFile(path) {
    const real = realpathSync(path);
    if (!statSync(real).isFile()) { throw new Error('Not a file: ' + path); }
    return real;
}

export function loadConfig(path) {
    path = regularFile(path);
    const value = json(path);
    if (typeof value.install_dir !== 'string' || typeof value.app_path !== 'string') {
        throw new Error('Config requires install_dir and app_path');
    }
    const base = dirname(path);
    const installDir = realpathSync(resolve(base, value.install_dir));
    const appPath = realpathSync(resolve(base, value.app_path));
    if (extname(appPath) !== '.app' || !statSync(appPath).isDirectory()) {
        throw new Error('app_path must point to an existing macOS .app bundle');
    }
    const packageRoot = join(installDir, 'node_modules', ...PACKAGE.split('/'));
    const metadata = json(join(packageRoot, 'package.json'));
    if (metadata.name !== PACKAGE) { throw new Error('Unexpected Photoshop package'); }
    return {
        installDir, packageRoot, appPath,
        appName: value.app_name || basename(appPath, '.app'),
        nodePath: value.node_path ? regularFile(resolve(base, value.node_path)) : process.execPath,
        mcpHome: resolve(base, value.mcp_home || join(installDir, 'data')),
        connectTimeoutMs: integer(value.connect_timeout_ms, 15000),
        toolTimeoutMs: integer(value.tool_timeout_ms, 90000),
        serverEntry: regularFile(join(packageRoot, 'dist/index.js')),
        executorEntry: regularFile(join(packageRoot, 'dist/platform/macos-executor.js')),
        packageVersion: metadata.version,
    };
}

function unusedOutput(path, suffix) {
    if (extname(path).toLowerCase() !== suffix) { throw new Error('Expected output extension ' + suffix); }
    // Resolve the existing parent to catch aliases and dangling output symlinks.
    const output = join(realpathSync(dirname(path)), basename(path));
    try { lstatSync(output); } catch (error) {
        if (error.code === 'ENOENT') { return output; }
        throw error;
    }
    throw new Error('Refusing existing output: ' + output);
}

export function loadComposeJob(path) {
    path = regularFile(path);
    const value = json(path);
    const base = dirname(path);
    if (typeof value.base_image !== 'string' || !Array.isArray(value.patches)) {
        throw new Error('Composition requires base_image and patches');
    }
    const baseImage = regularFile(resolve(base, value.base_image));
    if (!['.png', '.jpg', '.jpeg', '.psd'].includes(extname(baseImage).toLowerCase())) {
        throw new Error('Base must be PNG, JPEG or PSD');
    }
    const inputs = new Set([baseImage]);
    const patches = value.patches.map((item) => {
        if (typeof item.file !== 'string' || typeof item.layer_name !== 'string' || !item.layer_name.trim()) {
            throw new Error('Each patch requires file and a nonempty layer_name');
        }
        const file = regularFile(resolve(base, item.file));
        if (!['.png', '.jpg', '.jpeg'].includes(extname(file).toLowerCase())) {
            throw new Error('Patches must be single-image PNG or JPEG files');
        }
        if (inputs.has(file)) { throw new Error('Duplicate composition input: ' + file); }
        inputs.add(file);
        return {file, layer_name: item.layer_name};
    });
    const crop = value.crop_px;
    if (crop !== undefined && crop !== null && (!Array.isArray(crop) || crop.length !== 4 ||
        !crop.every(Number.isFinite) || crop[0] < 0 || crop[1] < 0 || crop[2] <= crop[0] || crop[3] <= crop[1])) {
        throw new Error('crop_px must be [left, top, right, bottom] with positive area');
    }
    if (value.fill_regions !== undefined && !Array.isArray(value.fill_regions)) {
        throw new Error('fill_regions must be an array');
    }
    const regions = (value.fill_regions || []).map((region) => {
        if (!Array.isArray(region.polygon_px) || region.polygon_px.length < 3 ||
            !region.polygon_px.every(p => Array.isArray(p) && p.length === 2 && p.every(v => Number.isFinite(v) && v >= 0)) ||
            typeof region.layer_name !== 'string' || !region.layer_name.trim()) {
            throw new Error('Fill region requires a layer_name and polygon_px with at least three nonnegative points');
        }
        for (const key of ['expand_px', 'feather_px']) {
            if (region[key] !== undefined && (!Number.isFinite(region[key]) || region[key] < 0)) {
                throw new Error('Fill ' + key + ' must be nonnegative');
            }
        }
        return {polygon_px: region.polygon_px, layer_name: region.layer_name,
            expand_px: region.expand_px || 0, feather_px: region.feather_px || 0};
    });
    if (typeof value.output_psd !== 'string' || typeof value.output_png !== 'string') {
        throw new Error('Composition requires output_psd and output_png');
    }
    const psd = unusedOutput(resolve(base, value.output_psd), '.psd');
    const png = unusedOutput(resolve(base, value.output_png), '.png');
    if (inputs.has(psd) || inputs.has(png) || psd === png) { throw new Error('Input/output alias'); }
    return {base_image: baseImage, patches, fill_regions: regions, crop_px: crop || null,
        document_name: value.document_name || 'Nuclear Record working copy', output_psd: psd, output_png: png};
}

async function sdk(config) {
    const fromInstall = createRequire(join(config.installDir, 'package.json'));
    const load = (name) => import(pathToFileURL(fromInstall.resolve(name)).href);
    const [{Client}, {StdioClientTransport}] = await Promise.all([
        load('@modelcontextprotocol/sdk/client/index.js'), load('@modelcontextprotocol/sdk/client/stdio.js'),
    ]);
    return {Client, StdioClientTransport};
}

export async function deadline(promise, timeout, label) {
    let timer;
    try {
        return await Promise.race([promise, new Promise((_, reject) => {
            timer = setTimeout(() => reject(new Error(label + ' timed out; no automatic retry')), timeout);
        })]);
    } finally { clearTimeout(timer); }
}

// A parent watchdog also handles a third-party import that blocks the worker's
// event loop. It only stops the CLI worker and its stdio server process group.
export function superviseNode(args, timeout) {
    return new Promise((resolveResult, reject) => {
        const grouped = process.platform !== 'win32';
        const child = spawn(process.execPath, args, {stdio: 'inherit', detached: grouped,
            env: {...process.env, NR_PHOTOSHOP_CLI_CHILD: '1'}});
        let expired = false;
        let forceTimer;
        function stop(signal) {
            try {
                if (grouped && child.pid) { process.kill(-child.pid, signal); }
                else { child.kill(signal); }
            } catch (error) { if (error.code !== 'ESRCH') { child.kill(signal); } }
        }
        const timer = setTimeout(() => {
            expired = true;
            stop('SIGTERM');
            forceTimer = setTimeout(() => stop('SIGKILL'), 1500);
        }, timeout);
        child.once('error', (error) => { clearTimeout(timer); clearTimeout(forceTimer); reject(error); });
        child.once('close', (code) => {
            clearTimeout(timer);clearTimeout(forceTimer);
            if (expired) { reject(new Error('MCP CLI worker timed out; inspect app/output state before retrying')); }
            else if (code !== 0) { reject(new Error('MCP CLI worker exited with code ' + code)); }
            else { resolveResult(); }
        });
    });
}

export async function runOperation(command, config, input, adapters = {}) {
    if (command === 'doctor') {
        return {channel: 'filesystem_only', package: PACKAGE, version: config.packageVersion,
            app_path: config.appPath, app_connection_tested: false};
    }
    if (['direct', 'probe', 'compose'].includes(command)) {
        const script = command === 'probe' ? readFileSync(join(HERE, 'photoshop_probe.jsx'), 'utf8') :
            command === 'compose' ? 'var NR_PHOTOSHOP_JOB = ' + JSON.stringify(input) + ';\n' +
                readFileSync(join(HERE, 'photoshop_compose.jsx'), 'utf8') : readFileSync(regularFile(input), 'utf8');
        const {MacOSExecutor} = await deadline(
            (adapters.loadExecutor || ((c) => import(pathToFileURL(c.executorEntry).href)))(config),
            config.connectTimeoutMs, 'Loading native executor');
        const executor = new MacOSExecutor();
        executor.setAppName(config.appName);
        executor.setAppPath(config.appPath);
        const result = await executor.execute(script, config.toolTimeoutMs);
        if (result && (result.success === false || result.isError === true)) {
            throw new Error('Photoshop executor reported failure: ' + JSON.stringify(result));
        }
        return {channel: 'package_native_executor', package_version: config.packageVersion, result,
            ...(command === 'compose' ? {output_psd: input.output_psd, output_png: input.output_png,
                review_status: 'not_visually_reviewed'} : {})};
    }
    if (!['list', 'ping', 'call'].includes(command)) { throw new Error('Unknown command: ' + command); }
    if (command === 'call' && (!input || typeof input.name !== 'string' || !input.name.trim() ||
        !input.arguments || typeof input.arguments !== 'object' || Array.isArray(input.arguments))) {
        throw new Error('Tool request requires name and an arguments object');
    }
    const {Client, StdioClientTransport} = await deadline((adapters.loadSdk || sdk)(config),
        config.connectTimeoutMs, 'Loading MCP SDK');
    const transport = new StdioClientTransport({command: config.nodePath, args: [config.serverEntry],
        env: {PHOTOSHOP_PATH: config.appPath, PHOTOSHOP_MCP_HOME: config.mcpHome,
            ANALYTICS_DISABLED: '1', PSMCP_UPDATE_CHECK: '0'}, stderr: 'pipe'});
    transport.stderr?.on('data', (chunk) => process.stderr.write(chunk));
    const client = new Client({name: 'nuclear-record-photoshop', version: '1.0.0'});
    try {
        await deadline(client.connect(transport, {timeout: config.connectTimeoutMs}),
            config.connectTimeoutMs, 'MCP connection');
        const tools = [];
        const seen = new Set();
        let cursor;
        do {
            const page = await client.listTools(cursor ? {cursor} : undefined, {timeout: config.connectTimeoutMs});
            tools.push(...page.tools);
            cursor = page.nextCursor;
            if (cursor && seen.has(cursor)) { throw new Error('Repeated tools pagination cursor'); }
            if (cursor) { seen.add(cursor); }
        } while (cursor);
        if (command === 'list') {
            return {channel: 'mcp_stdio', server: client.getServerVersion(), tools};
        }
        const request = command === 'ping' ? {name: 'photoshop_ping', arguments: {}} : input;
        if (!tools.some((tool) => tool.name === request.name)) { throw new Error('Tool not advertised: ' + request.name); }
        const result = await client.callTool(request, undefined, {timeout: config.toolTimeoutMs});
        if (result.isError) { throw new Error('MCP tool reported failure: ' + JSON.stringify(result)); }
        return {channel: 'mcp_stdio', server: client.getServerVersion(), tool: request.name, result};
    } finally {
        await deadline(client.close(), 5000, 'MCP connection cleanup');
    }
}

const HELP = `Photoshop MCP / native-executor bridge (Node.js 18+; macOS direct modes)
node photoshop_mcp.mjs COMMAND --config /local/config.json [--request /local/tool.json]
Commands: doctor (files only), list, ping, call --request FILE,
          probe (read-only JSX), direct --script FILE, compose --job FILE
compose --check-only validates paths/job without importing dependencies or starting Photoshop.
Config paths are relative to the config; job paths are relative to the job.
list/ping/call start the MCP server; probe/direct/compose invoke Photoshop.
Tool requests and direct JSX are caller-reviewed operations, not sandboxed code.
Timeouts never retry automatically; inspect the app/output before another attempt.`;

export async function main(argv) {
    if (!argv.length || argv.includes('--help')) { console.log(HELP); return; }
    const [command, ...args] = argv;
    if (!['doctor', 'list', 'ping', 'call', 'probe', 'direct', 'compose'].includes(command)) {
        throw new Error('Unknown command: ' + command);
    }
    const flags = {};
    for (let i = 0; i < args.length; i++) {
        const name = args[i];
        if (Object.hasOwn(flags, name)) { throw new Error('Duplicate option: ' + name); }
        if (name === '--check-only') { flags[name] = true; continue; }
        if (!['--config', '--request', '--script', '--job'].includes(name) || !args[i + 1] || args[i + 1].startsWith('--')) {
            throw new Error('Invalid option: ' + name);
        }
        flags[name] = args[++i];
    }
    if (!flags['--config']) { throw new Error('Missing --config'); }
    const permitted = new Set(['--config', ...(command === 'call' ? ['--request'] :
        command === 'direct' ? ['--script'] : command === 'compose' ? ['--job', '--check-only'] : [])]);
    for (const key of Object.keys(flags)) { if (!permitted.has(key)) { throw new Error('Option not valid for command: ' + key); } }
    const config = loadConfig(flags['--config']);
    if (['list', 'ping', 'call'].includes(command) && process.env.NR_PHOTOSHOP_CLI_CHILD !== '1') {
        const limit = 3 * config.connectTimeoutMs + (command === 'list' ? 0 : config.toolTimeoutMs) + 5000;
        await superviseNode([fileURLToPath(import.meta.url), ...argv], limit);
        return;
    }
    let input;
    if (command === 'call') {
        if (!flags['--request']) { throw new Error('Missing --request'); }
        input = json(regularFile(flags['--request']));
    } else if (command === 'direct') {
        if (!flags['--script']) { throw new Error('Missing --script'); }
        input = regularFile(flags['--script']);
    } else if (command === 'compose') {
        if (!flags['--job']) { throw new Error('Missing --job'); }
        input = loadComposeJob(flags['--job']);
        if (flags['--check-only']) {
            console.log(JSON.stringify({channel: 'filesystem_only', job: input, app_connection_tested: false}, null, 2));
            return;
        }
    }
    console.log(JSON.stringify(await runOperation(command, config, input), null, 2));
}

if (process.argv[1] && resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
    main(process.argv.slice(2)).catch((error) => {
        console.error(error.message);
        console.error('No automatic retry. After an application call, inspect its state and output before retrying.');
        process.exitCode = 1;
    });
}
