'use strict';
const fs=require('node:fs');
const {isDeepStrictEqual}=require('node:util');
const {loadOracle,encode}=require('./cvnss.cjs');
const MAX_BYTES=1024*1024;
function structured(oracle,source){
 if(typeof source!=='string'||Buffer.byteLength(source,'utf8')>MAX_BYTES)throw new RangeError('source size');
 const ir=encode(oracle,source);
 const spans=[];let at=0;
 for(const m of source.matchAll(/[\p{L}\p{M}]+|[^\p{L}\p{M}]+/gu)){
  const raw=m[0],end=at+Buffer.byteLength(raw,'utf8');
  const projected=oracle.fromCqn(raw).cvss;
  const span={start:at,end,raw,projection:projected,kind:'raw'};
  if(/^[\p{L}\p{M}]+$/u.test(raw)&&/^[a-z]+$/i.test(projected)){
   const a=oracle.inspectWord(projected,'cvss');
   span.kind=a.sources.length?'mapped-code':'unknown-code';
   span.codeInitial=a.initial;span.codeRime=a.codeVowel;span.candidates=[...a.candidates];span.canonical=a.selected;
   span.ambiguous=a.ambiguous;span.critical=a.critical;
  }
  spans.push(span);at=end;
 }
 return {...ir,schema:'cdc-structured-ir/0.1',byteLength:at,spans,spanProjectionMatches:spans.map(x=>x.projection).join('')===ir.cvss};
}
function restore(oracle,ir){
 if(!ir||!isDeepStrictEqual(structured(oracle,ir.source),ir))throw Error('IR mismatch');
 return ir.source;
}
module.exports={structured,restore};
if(require.main===module){const oracle=loadOracle(process.argv[2]);const source=JSON.parse(fs.readFileSync(0,'utf8'));const ir=structured(oracle,source);if(restore(oracle,ir)!==source)throw Error('roundtrip');console.log(JSON.stringify(ir,null,2));}
