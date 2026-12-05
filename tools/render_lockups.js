// Render "parakeet + GottaBudge" logos with transparent backgrounds.
// Usage: node tools/render_lockups.js   (needs Playwright + network for Google Fonts)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
const brand=path.join(__dirname,'..','brand');
(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2});
const img='data:image/png;base64,'+fs.readFileSync(path.join(brand,'mark-512.png')).toString('base64');
for(const [name,ink] of [['lockup-dark-text','#0b0b0b'],['lockup-light-text','#ffffff']]){
await p.setContent(`<html><head><link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@700&display=block" rel="stylesheet"><style>body{margin:0;background:transparent}#l{display:inline-flex;align-items:center;gap:22px;padding:16px 24px}img{width:150px;height:150px}span{font:700 112px/1 'Space Grotesk';letter-spacing:-.03em;color:${ink}}</style></head><body><div id="l"><img src="${img}"><span>GottaBudge</span></div></body></html>`,{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready);
if(!await p.evaluate(()=>document.fonts.check("700 112px 'Space Grotesk'")))throw new Error('Space Grotesk did not load');
await p.locator('#l').screenshot({path:path.join(brand,name+'.png'),omitBackground:true});console.log('wrote',name);}
await b.close()})();
