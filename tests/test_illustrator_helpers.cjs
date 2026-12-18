// Tests only pure helpers and fail-fast boundaries, without opening Illustrator.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const path = require('node:path');
const source = fs.readFileSync(path.join(__dirname,'../toolkit/scripts/job_helpers.jsxinc'),'utf8');
let payload = '{"title":"正常标题","x":2,"items":[true,null]}';
function File(name) { this.fsName=name; this.parent={fsName:'/job'}; this.open=()=>true;this.read=()=>payload;this.close=()=>{}; }
const env = {File, NUCLEAR_RECORD_JOB_FILE:'/job/chart.json', JSON:undefined, app:{documents:[],textFonts:{getByName:()=>({})}}};
vm.createContext(env); vm.runInContext(source,env);
assert.equal(env.nrReadJob().title,'正常标题');
payload = '{"x":(function(){throw new Error("executed")})()}';
assert.throws(()=>env.nrReadJob(),/invalid JSON/);
payload = '{"x":undefined}'; assert.throws(()=>env.nrReadJob(),/invalid JSON/);
env.app.documents=[{saved:false}]; assert.throws(()=>env.nrSavedDocuments(),/save your open/);
env.app.documents=[];
env.nrBoard({artboards:[{artboardRect:[0,0,1667,-2500]}]},{width:1667,height:2500});
assert.throws(()=>env.nrBoard({artboards:[{artboardRect:[0,0,1600,-2500]}]},{width:1667,height:2500}),/differs/);
assert.throws(()=>env.nrNamed({pageItems:[{name:'Logo',typename:'GroupItem',pageItems:[{typename:'RasterItem'}]}]},'Logo'),/original vector paths/);
const valid={name:'Logo',typename:'GroupItem',pageItems:[{typename:'PathItem'}]};
assert.equal(env.nrNamed({pageItems:[valid]},'Logo'),valid);
assert.throws(()=>env.nrNamed({pageItems:[valid,valid]},'Logo'),/ambiguous/);
console.log('Illustrator helper checks passed (JSON gate, document state, artboard, vector groups). No Illustrator execution.');

const layoutHelpers = {};
vm.createContext(layoutHelpers);
vm.runInContext(fs.readFileSync(path.join(__dirname, '../toolkit/helpers/chart-helpers/layout_helpers_excerpt.jsxinc'), 'utf8'), layoutHelpers);
const bar = {typename:'PathItem',filled:true,fillColor:{typename:'RGBColor',red:10,green:20,blue:30},stroked:false,strokeColor:{typename:'GrayColor',gray:0},strokeWidth:0,opacity:100,closed:true,width:42,position:[0,0]};
const label = {typename:'TextFrame',contents:'虚构标签'};
const audit = items => layoutHelpers.jsonEncode(layoutHelpers.signature(items));
const prior = audit([bar,label]);
bar.position = [100,200];
assert.equal(audit([bar,label]),prior,'moving layout preserves the checked data/style signature');
bar.width = 43;
assert.notEqual(audit([bar,label]),prior,'bar geometry changes must be detected');
bar.width = 42; label.contents = '意外改文';
assert.notEqual(audit([bar,label]),prior,'text changes must be detected');
console.log('Layout signature invariants passed; no Illustrator execution.');

// The outline is a measurement copy: alignment must preserve the original text.
const branding = {};
vm.createContext(branding);
vm.runInContext(fs.readFileSync(path.join(__dirname, '../toolkit/helpers/chart-helpers/branding_helpers_excerpt.jsxinc'), 'utf8'), branding);
for (const [align, expectedX] of [['left',90], ['center',70], ['right',50]]) {
  let removed = false, movement;
  const text = {contents:'虚构文字', duplicate:()=>({createOutline:()=>({visibleBounds:[10,-20,50,-40],remove:()=>{removed=true;}})}), translate:(dx,dy)=>{assert.equal(removed,true); movement=[dx,dy];}};
  branding.nrAlignEditableText(text,100,80,align);
  assert.deepEqual(movement,[expectedX,-50]);
  assert.equal(text.contents,'虚构文字');
}
let duplicateRemoved = false;
const failedText = {duplicate:()=>({createOutline:()=>{throw Error('missing glyph');},remove:()=>{duplicateRemoved=true;}}),translate:()=>assert.fail('failed measurement must not move original')};
assert.throws(()=>branding.nrAlignEditableText(failedText,100,80,'center'),/missing glyph/);
assert.equal(duplicateRemoved,true);
assert.throws(()=>branding.nrAlignEditableText(failedText,NaN,80,'left'),/finite/);
console.log('Editable text alignment preserves originals and cleans measurement copies; no Illustrator execution.');
