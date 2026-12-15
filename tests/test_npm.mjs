import assert from "node:assert/strict";
import * as c from "@cdcabi/core";
import {createCDC} from "@cdcabi/core/wasm";
const wasm=await createCDC();
assert.equal(c.base27Decode(c.base27Encode(c.ALPHABET)),c.ALPHABET);
assert.deepEqual([...c.pack([1,0,-1,1,0])],[196]);
for(let n=0;n<256;n++){
 const x=Array.from({length:n},(_,i)=>(i*71+n*13)%256-128),w=x.map((_,i)=>(i*17+n)%3-1);
 const b=c.pack(w),y=x.reduce((s,v,i)=>s+v*w[i],0);
 assert.deepEqual([...c.unpack(b,n)],w);
 assert.equal(c.dot(x,w),y);assert.equal(wasm.dot(x,w),y);assert.equal(wasm.packedDot(x,b),y);
}
assert.throws(()=>c.unpack([1],1));assert.throws(()=>wasm.packedDot([2],[1]));assert.throws(()=>wasm.dot([128],[1]));
console.log("npm installed + WASM parity PASS");
