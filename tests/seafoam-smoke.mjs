// SEAFOAM-specific browser regression: load the actual player with WebGL
// unavailable, advance, persist and reload. No external services required.
import assert from 'node:assert/strict';
import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { resolve, extname, join } from 'node:path';
import { chromium } from 'playwright';

const root=resolve('public');
const types={'.html':'text/html','.js':'text/javascript','.css':'text/css','.json':'application/json','.webp':'image/webp','.woff2':'font/woff2'};
const server=createServer(async(req,res)=>{
  try{
    let file=resolve(root,'.'+decodeURIComponent(new URL(req.url,'http://localhost').pathname));
    if(!file.startsWith(root+'/')&&file!==root)throw Error('Invalid path');
    if((await stat(file)).isDirectory())file=join(file,'index.html');
    res.writeHead(200,{'Content-Type':types[extname(file)]||'application/octet-stream'});
    res.end(await readFile(file));
  }catch{res.writeHead(404);res.end();}
});
await new Promise(r=>server.listen(0,'127.0.0.1',r));
const origin='http://127.0.0.1:'+server.address().port;
let browser;
try{
  browser=await chromium.launch({headless:true});
  const page=await browser.newPage({viewport:{width:390,height:844},isMobile:true,hasTouch:true,deviceScaleFactor:3});
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  // The painted visual novel must work even when the 3D module cannot download.
  await page.route(url=>url.pathname.endsWith('/world/world.js'),route=>route.abort());
  await page.goto(origin+'/playseafoam/');
  await page.getByRole('button',{name:'Begin journey',exact:true}).waitFor();
  await page.waitForFunction(()=>window.World?.failed===true);
  await page.getByRole('button',{name:'Begin journey',exact:true}).click();
  await page.getByRole('button',{name:'Read the prologue instead'}).click();
  await page.locator('.vn-next').first().waitFor();
  const saved=()=>page.evaluate(()=>JSON.parse(localStorage.getItem('seafoam-vn-v1')));
  assert.equal((await saved()).node,'arrival');
  await page.locator('.vn-next').first().click();
  assert.equal((await saved()).beat,1);
  await page.reload();
  await page.getByRole('button',{name:'Continue journey'}).click();
  await page.locator('.vn-dialogue').waitFor();
  assert.equal((await saved()).beat,1);
  await page.locator('#backBtn').click();
  assert.equal((await saved()).beat,0);
  assert.deepEqual(errors,[]);
  console.log('SEAFOAM mobile fallback, progression, reload and rewind passed.');
}finally{
  await browser?.close();
  await new Promise(r=>server.close(r));
}
