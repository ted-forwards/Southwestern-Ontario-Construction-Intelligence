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
