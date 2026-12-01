const { chromium } = require('playwright');
const fs = require('node:fs/promises');
const path = require('node:path');
(async () => {
  const out = path.resolve('docs/img');
  await fs.mkdir(out, { recursive: true });
  const browser = await chromium.launch({ headless: true, channel: process.env.README_BROWSER || 'chrome' });
  const context = await browser.newContext({ viewport: { width: 1280, height: 800 }, deviceScaleFactor: 1 });
  const panels = [];
  for (const [name, route, height] of [['FloodWatch','flood',600],['MineWatch','mine',480],['CropWatch','crop',660],['HeatWatch','heat',530]]) {
    const page = await context.newPage();
    await page.goto(`https://insightsafrica.org/ghana/${route}/`, { waitUntil:'domcontentloaded', timeout:45000 });
    await page.waitForTimeout(5000);
    const sidebar = page.locator('aside.sidebar');
    await sidebar.waitFor({timeout:15000});
    // Normalize punctuation only for the shared README image; retain all values and labels.
    await sidebar.evaluate(el => {
      const walk = document.createTreeWalker(el, NodeFilter.SHOW_TEXT);
      while (walk.nextNode()) walk.currentNode.nodeValue = walk.currentNode.nodeValue.replaceAll('\u2014', ',').replace(/(?<!\d)\u2013|\u2013(?!\d)/g, '-');
    });
    const box = await sidebar.boundingBox();
    if (!box || box.width > 450) throw new Error(`Unexpected sidebar geometry: ${name}`);
    const png = await page.screenshot({ clip:{x:box.x,y:box.y,width:box.width,height:Math.min(box.height,height)} });
    panels.push({ name, url:page.url(), image:png.toString('base64') });
    await page.close();
  }
  const gallery = await context.newPage();
  await gallery.setViewportSize({width:820,height:1580});
  await gallery.setContent(`<html><style>*{box-sizing:border-box}body{margin:0;background:#0a1524;color:#e9f0f8;font:16px Arial;padding:28px}h1{font-size:25px;margin:0 0 8px}p{color:#b6c4d6;font-size:13px;margin:0 0 22px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:20px}.panel{background:#101e30;border:1px solid #294056;border-radius:8px;overflow:hidden;height:715px}h2{font-size:18px;margin:15px}img{display:block;width:360px;margin:auto}footer{font-size:12px;color:#b6c4d6;margin-top:18px}</style><h1>Four views of environmental change</h1><p>Ghana panels from the live platform. Map layers excluded. Display punctuation normalized.</p><div class="grid">${panels.map(p=>`<div class="panel"><h2>${p.name}</h2><img src="data:image/png;base64,${p.image}"></div>`).join('')}</div><footer>Captured ${new Date().toISOString().slice(0,10)} | insightsafrica.org | CHIRPS, Sentinel-2, MODIS and Landsat-derived indicators</footer></html>`);
  await gallery.screenshot({path:path.join(out,'modules.png'),fullPage:true});
  await fs.writeFile(path.join(out,'capture.json'),JSON.stringify({captured:new Date().toISOString(),viewport:'1280x800',panels:panels.map(({name,url})=>({name,url}))},null,2));
  await browser.close();
  console.log('Created docs/img/modules.png');
})().catch(e=>{console.error(e);process.exit(1)});
