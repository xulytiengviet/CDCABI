import {MAX_DOT} from "./index.mjs";
export function bind(m){
 function alloc(n){const p=m._malloc(Math.max(n,1));if(!p)throw Error("WASM allocation");return p;}
 function run(x,w,packed){
  const a=Array.from(x),b=Array.from(w);if(a.length>MAX_DOT||a.some(v=>!Number.isInteger(v)||v< -128||v>127)||b.some(v=>!Number.isInteger(v)||v<(packed?0:-1)||v>(packed?242:1))||b.length!==(packed?Math.ceil(a.length/5):a.length))throw new RangeError("shape/dtype");
  const ps=[];const get=n=>{let p=alloc(n);ps.push(p);return p;};
  try{let p=get(a.length),q=get(b.length),o=get(4);m.HEAP8.set(a,p);m.HEAPU8.set(b,q);let s=packed?m._cdc_t5_dot_i8(p,q,b.length,a.length,o):m._cdc_trit_dot_i8(p,q,a.length,o);if(s)throw new RangeError("CDC "+s);return m.HEAP32[o>>2];}finally{ps.forEach(p=>m._free(p));}
 }
 return Object.freeze({dot:(x,w)=>run(x,w,false),packedDot:(x,w)=>run(x,w,true),backend:"wasm"});
}
