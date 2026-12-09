// Application-object simulations only; never launch Illustrator.
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const assert = require('node:assert/strict');
const {test} = require('node:test');
const root = path.join(__dirname, '../toolkit/scripts');
function setup(job, options = {}) {
  const writes = {}, events = [];
  const files = new Set(['/job/input.ai', ...(options.exists || [])]);
  function File(name) {
    this.fsName = name; this.name = path.basename(name); this.parent = {fsName:'/job', exists:true};
    Object.defineProperty(this, 'exists', {get: () => files.has(name)});
    this.alias = false; this.open = () => true;
    this.read = () => JSON.stringify(job); this.close = () => {};
    this.write = text => { writes[name] = text; files.add(name); return true; };
  }
  const env = {File, NUCLEAR_RECORD_JOB_FILE:'/job/job.json', events,
    SaveOptions:{DONOTSAVECHANGES:'discard'}, IllustratorSaveOptions:function(){}};
  vm.createContext(env);
  vm.runInContext(`
    var user = {saved:false, fullName:{fsName:'/job/user.ai'}, close:function(){events.push('CLOSED_USER');}};
    var source = {artboards:[{artboardRect:[0,100,120,0]}], layers:[{name:'Layer',visible:true,locked:false}],
      rasterItems:[],placedItems:[],pathItems:[{filled:true,fillColor:{typename:'GrayColor',gray:20}}],groupItems:[],
      textFrames:[{contents:'AB',geometricBounds:[0,100,20,80],hidden:false,characters:[
        {characterAttributes:{textFont:{name:'OldTitle'},size:20,fillColor:{typename:'GrayColor',gray:0}}},
        {characterAttributes:{textFont:{name:'Body'},size:12,fillColor:{typename:'GrayColor',gray:0}}}]}],
      close:function(){events.push('closed_source');app.documents=[user];},
      saveAs:function(file){events.push('saved:'+file.fsName);}};
    var app={version:'mock',documents:[user],activeDocument:user,
      textFonts:{getByName:function(name){if(name==='Absent')throw Error('missing');return {name:name};}},
      open:function(){events.push('opened');this.documents.push(source);this.activeDocument=source;return source;}};
  `, env);
  vm.runInContext(fs.readFileSync(path.join(root,'job_helpers.jsxinc'),'utf8'), env);
  return {env, writes, events, run(name) { return vm.runInContext(fs.readFileSync(path.join(root,name),'utf8').replace(/^#target.*$/gm,''), env); }};
}
test('inspection reads mixed fonts and restores unrelated unsaved document', () => {
  const s = setup({input_ai:'input.ai',output_report:'report.json'});
  assert.match(s.run('inspect_illustrator.jsx'), /INSPECT_OK/);
  const report = JSON.parse(s.writes['/job/report.json']);
  assert.equal(report.texts[0].text,'AB');
  assert.deepEqual(report.texts[0].styles.map(x => x.font), ['OldTitle','Body']);
  assert.deepEqual(report.artboards[0].bounds_pt,[0,100,120,0]);
  assert.equal(s.env.app.activeDocument,s.env.user);
  assert.deepEqual(s.events,['opened','closed_source']);
});
test('existing report and already-open input fail before opening anything', () => {
  const s = setup({input_ai:'input.ai',output_report:'report.json'}, {exists:['/job/report.json']});
  assert.throws(() => s.run('inspect_illustrator.jsx'), /new JSON/);
  assert.deepEqual(s.events,[]);
  const u = setup({input_ai:'input.ai',output_report:'report.json'});
  u.env.user.fullName.fsName = '/job/input.ai';
  assert.throws(() => u.run('inspect_illustrator.jsx'), /already open/);
  assert.deepEqual(u.events,[]);
});
test('font map changes matching characters only and saves a separate copy', () => {
  const s = setup({input_ai:'input.ai',output_ai:'new.ai',font_map:{OldTitle:'NewTitle'}});
  assert.match(s.run('replace_illustrator_fonts.jsx'), /changed_characters=1/);
  assert.deepEqual(s.env.source.textFrames[0].characters.map(x => x.characterAttributes.textFont.name).join(','), 'NewTitle,Body');
  assert.deepEqual(s.events,['opened','saved:/job/new.ai','closed_source']);
  assert.equal(s.env.app.activeDocument,s.env.user);
});
test('missing target font, existing output and unmatched maps never save', () => {
  const a = setup({input_ai:'input.ai',output_ai:'new.ai',font_map:{OldTitle:'Absent'}});
  assert.throws(() => a.run('replace_illustrator_fonts.jsx'), /font unavailable/);
  assert.deepEqual(a.events,[]);
  const b = setup({input_ai:'input.ai',output_ai:'new.ai',font_map:{Other:'NewTitle'}});
  assert.throws(() => b.run('replace_illustrator_fonts.jsx'), /no characters match/);
  assert.deepEqual(b.events,['opened','closed_source']);
  const c = setup({input_ai:'input.ai',output_ai:'new.ai',font_map:{OldTitle:'NewTitle'}}, {exists:['/job/new.ai']});
  assert.throws(() => c.run('replace_illustrator_fonts.jsx'), /new AI/);
  assert.deepEqual(c.events,[]);
});
test('editing failure discards working document and restores active document', () => {
  const s = setup({input_ai:'input.ai',output_ai:'new.ai',font_map:{OldTitle:'NewTitle'}});
  Object.defineProperty(s.env.source.textFrames[0].characters[0].characterAttributes,'textFont', {
    get:()=>({name:'OldTitle'}), set:()=>{throw Error('locked character');}
  });
  assert.throws(() => s.run('replace_illustrator_fonts.jsx'), /locked character/);
  assert.deepEqual(s.events,['opened','closed_source']);
  assert.equal(s.env.app.activeDocument,s.env.user);
});
