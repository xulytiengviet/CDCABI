'use strict';
const create=require('./cdcabi.cjs');
(async()=>{
 const m=await create();
 const a=m._malloc(6),w=m._malloc(6),p=m._malloc(2),o=m._malloc(4);
 try{
  m.HEAP8.set([8,2,5,1,3,7],a);m.HEAP8.set([1,-1,0,1,-1,1],w);
  if(m._cdc_t5_pack(w,6,p,2)||m._cdc_t5_dot_i8(a,p,2,6,o)||m.HEAP32[o>>2]!==11)throw Error('WASM packed dot mismatch');
  console.log('WASM packed dot PASS 11');
 }finally{[a,w,p,o].forEach(v=>m._free(v));}
})().catch(e=>{console.error(e);process.exitCode=1;});
