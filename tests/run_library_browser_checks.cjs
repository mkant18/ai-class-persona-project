/* Offline browser acceptance. node tests/run_library_browser_checks.cjs <edition-dir> <evidence-dir> [source-run-dir]
 * Uses installed Playwright; no packages, providers, or network requests. */
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const {pathToFileURL, fileURLToPath} = require('node:url');
const {spawnSync} = require('node:child_process');
const {chromium} = require(process.env.CHAMBER_PLAYWRIGHT || 'C:/Users/micha/.codex/tools/reel10/node_modules/playwright');
const edition = path.resolve(process.argv[2]);
const output = path.resolve(process.argv[3]);
const source = path.resolve(process.argv[4] || 'process/runs/ask-002');
fs.mkdirSync(output, {recursive:true});
const modelPath = path.join(output, 'source-model.json');
const exported = spawnSync('python', ['-c', 'import hashlib,json,sys; from scripts.run_library import load_run; from pathlib import Path; m=load_run(sys.argv[1]); data={k:m[k] for k in ("run_id","roster","ballots","briefs","research","result")}; data["stages"]={k:{"prompt_sha256":hashlib.sha256(v["prompt"].encode("utf-8")).hexdigest()} for k,v in m["stages"].items()}; Path(sys.argv[2]).write_text(json.dumps(data,ensure_ascii=False,default=str),encoding="utf-8")', source, modelPath], {encoding:'utf8'});
if (exported.status !== 0) throw Error(exported.stderr || 'Source model export failed');
const model = JSON.parse(fs.readFileSync(modelPath, 'utf8'));
const text = e => {const b=typeof e.body==='object'?e.body:{text:e.body}; for(const k of ['text','rationale','content','answer']) if(typeof b[k]==='string') return b[k]; throw Error('Expected source text');};
const hash = data => crypto.createHash('sha256').update(data).digest('hex');
const root = pathToFileURL(path.join(edition,'index.html')).href;
const run = new URL(`runs/${encodeURIComponent(model.run_id)}/`, root).href;
const report = {status:'running',entry:root,source,checks:[],errors:[],network:[],limitations:[
  'Static archived reader only; no live model, broker, account, filing destination, or production security qualification.',
  '200% test doubles computed font sizes; it does not establish native browser zoom behavior.',
  'Chromium file:// opens raw JSON in the tab despite the download attribute; native download was not established. Raw response bytes are checked independently.',
  'Automated Chromium keyboard and screenshots are not assistive-technology or human usability acceptance.'
]};
(async()=>{
 const browser=await chromium.launch({headless:true}); report.browser=browser.version();
 const context=await browser.newContext({viewport:{width:1440,height:1000},reducedMotion:'reduce',acceptDownloads:true});
 await context.route(/^https?:/, async route=>{report.network.push(route.request().url());await route.abort();});
 const page=await context.newPage();
 page.on('pageerror',e=>report.errors.push(e.message));
 page.on('console',m=>{if(m.type()==='error')report.errors.push(m.text());});
 page.on('requestfailed',r=>report.errors.push(`${r.url()}: ${r.failure()?.errorText}`));
 const check=async(name,fn)=>{try{const detail=await fn();report.checks.push({name,status:'pass',detail});}catch(e){report.checks.push({name,status:'fail',error:String(e.stack).slice(0,3000)});console.error(name+': '+e.message);}};
 const go=rel=>page.goto(new URL(rel,run).href);
 const noOverflow=async()=>assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),'horizontal viewport overflow');
 const citations=[];
 try {
 await check('root navigation and keyboard skip',async()=>{
   await page.goto(root);await page.keyboard.press('Tab');assert.equal(await page.locator(':focus').textContent(),'Skip to content');
   assert.ok((await page.locator('.skip').boundingBox()).x>=0);await page.keyboard.press('Enter');assert.equal(new URL(page.url()).hash,'#main');
   await page.keyboard.press('Tab');assert.equal(await page.locator(':focus').getAttribute('href'),await page.locator('main a').first().getAttribute('href'));
   await page.keyboard.press('Enter');await page.waitForURL(new URL('index.html',run).href);
   assert.equal(await page.locator('h1').textContent(),'Run overview');assert.equal(await page.locator('tbody tr').count(),9);
   await page.screenshot({path:path.join(output,'desktop-overview.png')});
 });
 for(const actor of model.roster) await check(`paired source equality: ${actor}`,async()=>{
   await go('index.html');await page.locator('tbody').getByRole('link',{name:actor,exact:true}).click();
   for(const [prefix,collection] of [['vote','ballots'],['brief','briefs']]){
     const actual=await page.locator(`.pair p[id^="${prefix}-"]`).allTextContents();assert.equal(actual.join('\n\n'),text(model[collection][actor]));
   }
   await page.getByRole('link',{name:'Jump to brief',exact:true}).click();assert.equal(new URL(page.url()).hash,'#brief');
   await page.getByRole('link',{name:'Return to vote',exact:true}).click();assert.equal(new URL(page.url()).hash,'#vote');
   citations.push(...await page.locator('.pair p a').evaluateAll(as=>as.map(a=>({target:a.href,back:new URL('#'+a.closest('p').id,location.href).href}))));
   if(actor===model.roster[0]){await page.evaluate(()=>scrollTo(0,0));await page.screenshot({path:path.join(output,'desktop-pair.png')});}
 });
 await check('selected author and dissent navigation',async()=>{
   await go(`justices/${model.roster[0]}.html`);await page.getByRole('link',{name:'Selected author',exact:true}).click();
   assert.equal(await page.locator('h1').textContent(),model.result.tally.author);
   await page.locator('main').getByRole('link',{name:'Dissent',exact:true}).click();
   const actor=await page.locator('h1').textContent();assert.equal(model.briefs[actor].body.kind,'dissent');assert.notEqual(actor,model.result.tally.author);
 });
 await check('citation targets and return backlinks',async()=>{
   assert.ok(citations.length>0);
   for(const filename of ['timeline.html','research.html']){
     await go(filename);
     const targets=await page.locator('article[id]').evaluateAll(es=>Object.fromEntries(es.map(e=>[e.id,[...e.querySelectorAll('a')].map(a=>a.href)])));
     for(const citation of citations.filter(c=>new URL(c.target).pathname.endsWith('/'+filename))){
       const id=decodeURIComponent(new URL(citation.target).hash.slice(1));assert.ok(targets[id],`missing ${id}`);assert.ok(targets[id].includes(citation.back),`missing backlink ${id} -> ${citation.back}`);
     }
   }
   const chosen=citations[0];await page.goto(chosen.back);await page.locator('.pair p a').first().click();
   assert.equal(page.url(),chosen.target);const returns=page.locator(`article[id="${new URL(chosen.target).hash.slice(1)}"] a`);
   const returnIndex=await returns.evaluateAll((as,target)=>as.findIndex(a=>a.href===target),chosen.back);assert.ok(returnIndex>=0);await returns.nth(returnIndex).click();
   assert.equal(page.url(),chosen.back);
   return {checked:citations.length};
 });
 await check('all captured research source equality',async()=>{
   await go('research.html');for(const [id,item] of Object.entries(model.research))assert.equal(await page.locator(`article[id="${id}"] pre`).first().textContent(),item.text);
   return {excerpts:Object.keys(model.research).length};
 });
 await check('all frozen prompts and raw file response bytes',async()=>{
   await go('stages.html');assert.equal(await page.locator('main>ul>li').count(),Object.keys(model.stages).length);
   let downloaded=0;
   for(const [name,stage] of Object.entries(model.stages)){
     await go(`stages/${encodeURIComponent(name)}.html`);assert.equal(hash(await page.locator('main>pre').first().textContent()),stage.prompt_sha256);
     await page.getByRole('link',{name:'Open warning-labeled raw downloads',exact:true}).click();
     const links=page.locator('a[download]');assert.ok(await links.count()>0);
     if(downloaded===0){
       const link=links.first();const target=await link.getAttribute('href');const original=path.join(source,'stages',name,decodeURIComponent(target));
       const [response]=await Promise.all([page.waitForNavigation(),link.click()]);
       const raw=await response.body();const saved=path.join(output,'opened-raw-stage.json');fs.writeFileSync(saved,raw);assert.equal(hash(raw),hash(fs.readFileSync(original)));downloaded++;
     }
   }
   return {prompts:Object.keys(model.stages).length,rawBrowserResponses:downloaded,nativeDownload:false};
 });
 await check('filing distinguishes pending destinations',async()=>{
   await go('filing.html');const body=await page.locator('main').textContent();
   for(const term of ['notion readback','github repository','live gitbook rendering','does not check current destination availability','unconfirmed'])assert.ok(body.includes(term),term);
 });
 await check('themes',async()=>{
   await go('index.html');const background=()=>page.locator('body').evaluate(e=>getComputedStyle(e).backgroundColor);
   await page.locator('#theme-light').check();const light=await background();await page.locator('#theme-dark').check();const dark=await background();assert.notEqual(light,dark);
   await page.emulateMedia({colorScheme:'dark'});await page.locator('#theme-system').check();assert.equal(await background(),dark);
   await page.emulateMedia({colorScheme:'light'});assert.equal(await background(),light);
 });
 await check('print media retains all nine exact pairs',async()=>{
   await go('print-all.html');await page.emulateMedia({media:'print'});assert.equal(await page.locator('header').isVisible(),false);assert.equal(await page.locator('nav').isVisible(),false);
   const pairs=page.locator('main>section');for(let i=0;i<model.roster.length;i++){const ps=pairs.nth(i).locator('pre');const actor=model.roster[i];assert.equal(await ps.nth(0).textContent(),text(model.ballots[actor]));assert.equal(await ps.nth(1).textContent(),text(model.briefs[actor]));}
   assert.ok((await page.locator('main').textContent()).includes('Citation appendix'));await page.screenshot({path:path.join(output,'print-media.png')});await page.emulateMedia({media:'screen'});
 });
 for(const width of [320,1440]) await check(`layout ${width}px and doubled text`,async()=>{
   await page.setViewportSize({width,height:1000});
   for(const route of ['index.html',`justices/${model.roster[0]}.html`,'research.html','stages.html','filing.html']){
     await go(route);await noOverflow();
     await page.evaluate(()=>{const sizes=[...document.body.querySelectorAll('*')].map(e=>[e,parseFloat(getComputedStyle(e).fontSize)]);for(const [e,n]of sizes)e.style.fontSize=(2*n)+'px';});
     await noOverflow();
     const labels=await page.locator('.theme label').evaluateAll(es=>es.map(e=>{
       const range=document.createRange(),walker=document.createTreeWalker(e,NodeFilter.SHOW_TEXT),boxes=[];let node;
       while((node=walker.nextNode()))if(node.textContent.trim()){range.selectNodeContents(node);boxes.push(...range.getClientRects());}
       const rect=e.getBoundingClientRect();return {text:e.textContent.trim(),lines:new Set(boxes.map(r=>Math.round(r.top))).size,left:rect.left,right:rect.right,width:innerWidth};
     }));
     for(const label of labels){assert.ok(label.left>=0&&label.right<=label.width+1,`theme label outside viewport: ${label.text}`);assert.equal(label.lines,1,`theme label split across lines: ${label.text}`);}
     if(route.startsWith('justices/'))await page.screenshot({path:path.join(output,width===320?'mobile-320-text200.png':'desktop-text200.png')});
   }
   if(width===320){await go(`justices/${model.roster[0]}.html`);await page.screenshot({path:path.join(output,'mobile-320.png')});assert.equal(await page.locator('.pair').evaluate(e=>getComputedStyle(e).gridTemplateColumns.split(' ').length),1);}
 });
 await check('no browser/resource errors or network requests',async()=>{assert.deepEqual(report.network,[]);assert.deepEqual(report.errors,[]);});
 }finally{
   report.status=report.checks.some(c=>c.status==='fail')?'fail':'pass';
   fs.writeFileSync(path.join(output,'browser-verdict.json'),JSON.stringify(report,null,2)+'\n');await browser.close();
 }
 console.log(JSON.stringify({status:report.status,checks:report.checks.length,failed:report.checks.filter(c=>c.status==='fail').map(c=>c.name)}));
 if(report.status!=='pass')process.exitCode=1;
})().catch(e=>{console.error(String(e.stack).slice(0,4000));process.exitCode=1;});
