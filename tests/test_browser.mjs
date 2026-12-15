import {chromium,firefox,webkit} from "playwright";
import {createServer} from "node:http";
import {readFile} from "node:fs/promises";
import {resolve} from "node:path";
import assert from "node:assert/strict";
const files=new Map([
 ["/wasm_vectors.mjs",resolve("sdk_tests/wasm_vectors.mjs")],
 ...["wasm-browser.mjs","wasm-wrap.mjs","cdc-browser.mjs","index.mjs"].map(n=>["/"+n,resolve("packages/npm",n)])
]);
const server=createServer(async(req,res)=>{
 try{
  const p=new URL(req.url,"http://localhost").pathname;
  if(p==="/"){res.setHeader("Content-Type","text/html; charset=utf-8");return res.end("<!doctype html><meta charset=utf-8>CDC");}
  const file=files.get(p);if(!file){res.statusCode=404;return res.end("not found");}
  const body=await readFile(file);res.setHeader("Content-Type","text/javascript; charset=utf-8");res.end(body);
 }catch(e){console.error("fixture server",e.message);res.statusCode=500;res.end("fixture error");}
});
await new Promise(r=>server.listen(0,"127.0.0.1",r));const url="http://127.0.0.1:"+server.address().port;
const name=process.env.CDC_BROWSER||"chromium";const type={chromium,firefox,webkit,chrome:chromium,msedge:chromium}[name];let browser;
try{
 for(const p of files.keys()){const r=await fetch(url+p);assert.equal(r.status,200,p);assert.match(r.headers.get("content-type"),/javascript/);}
 assert.equal((await fetch(url+"/README.md")).status,404);
 if(!type)throw Error("unknown browser");
 browser=await type.launch({headless:true,...(["chrome","msedge"].includes(name)?{channel:name}:{})});
 const page=await browser.newPage();page.on("requestfailed",r=>console.error("request failed",r.url(),r.failure()));
 page.on("response",r=>{if(r.status()>=400)console.error("HTTP",r.status(),r.url());});
 await page.route("**/*",r=>r.request().url().startsWith(url+"/")?r.continue():r.abort());
 await page.goto(url);
 const v=await page.evaluate(async()=>{const {createCDC}=await import("/wasm-browser.mjs");const {verify}=await import("/wasm_vectors.mjs");return verify(await createCDC());});
 assert.equal(v,"WASM full numerical surface PASS");console.log(name,v);
}finally{if(browser)await browser.close();server.close();}
