const fs=require('node:fs'),vm=require('node:vm'),path=require('node:path');
const root=path.join(__dirname,'..'),data=path.join(root,'data');
const rows=JSON.parse(fs.readFileSync(path.join(data,'companies.json'),'utf8'));
const ctx=vm.createContext({rows});
const companies=vm.runInContext(fs.readFileSync(path.join(root,'intelligence-core.js'),'utf8')+`
rows.filter(x=>route(x)&&breadth(x)>=4).sort((a,b)=>screening(b).total-screening(a).total||completeness(a)-completeness(b)||a.id.localeCompare(b.id)).map(x=>({id:x.id,name:x.name,city:x.city,screening:screening(x).total,completeness:completeness(x),roles:['Owner / president','Finance / controller','Operations / fleet / risk'],status:'pending role verification'}))
`,ctx);
const report={snapshot:new Date().toISOString().slice(0,10),note:'Research targets, not verified people or consent. Role completion is not tracked in this generated snapshot.',companies};
const target=path.join(data,'decision-maker-queue.json');fs.writeFileSync(target+'.tmp',JSON.stringify(report,null,2)+'\n');fs.renameSync(target+'.tmp',target);
console.log('Research queue: '+companies.length+' companies');
