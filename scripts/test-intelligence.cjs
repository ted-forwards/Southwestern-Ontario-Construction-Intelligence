const fs=require('node:fs'),vm=require('node:vm'),assert=require('node:assert/strict'),path=require('node:path');
const root=path.join(__dirname,'..');
const rows=JSON.parse(fs.readFileSync(path.join(root,'data/companies.json'),'utf8'));
const ctx=vm.createContext({rows,assert});
vm.runInContext(fs.readFileSync(path.join(root,'intelligence-core.js'),'utf8')+`
assert.equal(screening({sector:'unverified'}).total,0);
assert.equal(route({phone:'Not verified'}),false);
assert.equal(completeness({}),0);
for(const x of rows){
 const s=screening(x);
 assert.ok(s.total>=0&&s.total<=100);
 assert.equal(s.total,s.coverage+s.procurement+s.scale);
 assert.ok(completeness(x)>=0&&completeness(x)<=6);
 assert.equal(new Set(exposure(x)).size,exposure(x).length);
}
`,ctx);
console.log('Shared scoring checks passed for '+rows.length+' records');

const candidateContext=require('node:vm').createContext({});require('node:vm').runInContext(require('node:fs').readFileSync('intelligence-core.js','utf8')+`
if(candidateScreen({id:'A',sector:'Civil infrastructure'}).opportunity!==20)throw Error('Sector cap failed');
if(candidateScreen({id:'A',sector:'Engineering'}).opportunity!==20)throw Error('Sector parity failed');
if(candidateScreen({id:'A',sector:'Engineering'},[{id:'A',status:'Recorded award',verified:true}]).opportunity!==60)throw Error('Verified award failed');
if(!candidateScreen({id:'A'}).missingProjectEvidence)throw Error('Missing evidence distinction failed');
`,candidateContext);
