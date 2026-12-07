// uso: node tools/shot.js file.html file.png  (richiede: npm i playwright && npx playwright install chromium)
const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.resolve(process.argv[2]));await p.screenshot({path:process.argv[3]});await b.close();})();
