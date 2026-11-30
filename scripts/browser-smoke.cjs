const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const master=JSON.parse(require('node:fs').readFileSync(require('node:path').join(__dirname,'../data/companies.json'),'utf8'));
assert.ok(master.length>0,'Master database must not be empty');
(async()=>{const browser=await chromium.launch({headless:true});try{
for(const width of [1280,390]){
const page=await browser.newPage({viewport:{width,height:900}});
const errors=[];page.on('pageerror',e=>errors.push(e.message));
await page.route('https://**/*',r=>r.abort());
for(const file of ['index.html','dashboard.html','top100.html','tenders.html','map.html','insurance.html','research.html','executive.html','roadmap.html']){
errors.length=0;
await page.goto('http://127.0.0.1:8000/'+file);
await page.waitForLoadState('networkidle');
assert.equal(await page.locator('nav a').count(),9,file+' navigation');
assert.equal(errors.length,0,file+': '+errors.join('; '));
if(file==='roadmap.html'){await page.locator('#q').fill('geocoding');assert.ok(await page.locator('#phases details').count());}
if(file==='research.html'){await page.locator('#gap').selectOption('priority');assert.ok(await page.locator('#count').innerText());}
if(file==='executive.html'){assert.ok(await page.locator('#top tr').count());}
console.log(width,file,'passed');
}
await page.goto('http://127.0.0.1:8000/company.html?id=SOCI-0001');
await page.waitForLoadState('networkidle');
assert.match(await page.locator('#status').innerText(),/Loaded company SOCI-0001/);
assert.match(await page.locator('#profile').innerText(),/Who should I contact/);
assert.match(await page.locator('#profile').innerText(),/Introductory call preparation/);
assert.match(await page.locator('#profile').innerText(),/not identified people/);
await page.evaluate(()=>{window.print=()=>{window.__printCalled=true}});
await page.locator('#print').click();
assert.equal(await page.evaluate(()=>window.__printCalled),true);
await page.goto('http://127.0.0.1:8000/compare.html?id=SOCI-0001');
await page.waitForLoadState('networkidle');
await page.locator('#b').selectOption('SOCI-0002');
assert.equal(await page.locator('#comparison thead th').count(),3);
assert.match(await page.locator('#comparison').innerText(),/Opportunity screening/);
await page.goto('http://127.0.0.1:8000/territories.html');
await page.waitForLoadState('networkidle');
assert.match(await page.locator('#status').innerText(),/Loaded .* records/);
await page.locator('#territory').selectOption('Elgin');
const prospectCount=await page.locator('#prospects a').count();
assert.ok(prospectCount);
const downloadPromise=page.waitForEvent('download');
await page.locator('#export').click();
const download=await downloadPromise;
assert.equal(download.suggestedFilename(),'territory-prospects.csv');
const csv=require('node:fs').readFileSync(await download.path(),'utf8');
assert.match(csv,/^"ID","Company","City","Territory","Screening","Contact route"/);
assert.equal(csv.split('\n').length,prospectCount+1);
assert.ok(csv.split('\n').slice(1).every(line=>line.includes(',"Elgin",')));
for(const file of ['insurance.html','executive.html']){
await page.goto('http://127.0.0.1:8000/'+file);
await page.waitForLoadState('networkidle');
await page.locator('#salesRegion').selectOption('Elgin');
if(file==='executive.html')assert.match(await page.locator('#status').innerText(),new RegExp('^\\d+ of '+master.length+' master records'));
else assert.ok(await page.locator('#list article').count());
}
await page.close();
}
}finally{await browser.close()}})().catch(e=>{console.error(e);process.exitCode=1});
