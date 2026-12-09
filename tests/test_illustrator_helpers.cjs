// Tests only pure helpers and fail-fast boundaries, without opening Illustrator.
const fs = require('node:fs');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const path = require('node:path');
const source = fs.readFileSync(path.join(__dirname,'../skills/nuclear-record-workflow/scripts/job_helpers.jsxinc'),'utf8');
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
