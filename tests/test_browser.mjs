import {chromium} from "playwright";
import {createServer} from "node:http";
import {readFile} from "node:fs/promises";
import {resolve} from "node:path";
const root=resolve("packages/npm");
const server=createServer(async(req,res)=>{try{const p=new URL(req.url,"http://localhost").pathname;if(p==="/"){res.setHeader("Content-Type","text/html");return res.end("<!doctype html><meta charset=utf-8>CDC");}if(!/^\/[a-zA-Z0-9.-]+\.mjs$/.test(p))throw Error("path");res.setHeader("Content-Type","text/javascript");res.end(await readFile(resolve(root,p.slice(1))));}catch{res.statusCode=404;res.end();}});
await new Promise(r=>server.listen(0,"127.0.0.1",r));const url="http://127.0.0.1:"+server.address().port;
const browser=await chromium.launch({headless:true});try{const page=await browser.newPage();await page.route("**/*",r=>r.request().url().startsWith(url+"/")?r.continue():r.abort());await page.goto(url);const v=await page.evaluate(async()=>{const {createCDC}=await import("/wasm-browser.mjs");const {pack}=await import("/index.mjs");return (await createCDC()).packedDot([8,2,5,1,3,7],pack([1,-1,0,1,-1,1]));});if(v!==11)throw Error("browser mismatch");console.log("Chromium local WASM PASS");}finally{await browser.close();server.close();}
