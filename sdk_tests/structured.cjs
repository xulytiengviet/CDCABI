'use strict';
const assert=require('node:assert/strict');
const {loadOracle}=require('../adapters/cvnss.cjs');
const {structured,restore}=require('../adapters/structured.cjs');
const c=loadOracle(process.argv[2]);
const audit=c.audit();assert.equal(audit.baseRows,758);assert.equal(audit.totalPatchEntries,336);assert.equal(audit.ambiguityGroups,56);assert.equal(audit.criticalCollisionGroups,5);assert.equal(c.selfTest().tests,23);
for(const source of ['','Việt Nam ở khu vực nào?','sẽ hề mồ mộ võ','a\u0301 🙂\r\nAPI','\u0000汉字','=\u0338 test']){
 const ir=structured(c,source);assert.equal(restore(c,ir),source);const b=Buffer.from(source);
 assert.equal(ir.byteLength,b.length);
 let at=0;for(const s of ir.spans){assert.equal(s.start,at);assert.equal(b.subarray(s.start,s.end).toString('utf8'),s.raw);at=s.end;}assert.equal(at,b.length);
 assert.equal(ir.spans.map(s=>s.raw).join(''),source);assert.equal(ir.cvss,c.fromCqn(source).cvss);
}
const ir=structured(c,'hề sẽ mồ mộ võ');assert.ok(ir.spans.some(s=>s.critical&&s.ambiguous));ir.spans[0].start=9;assert.throws(()=>restore(c,ir));
assert.throws(()=>structured(c,'\ud800'));assert.throws(()=>structured(c,'a'.repeat(1024*1024+1)));
console.log('Structured IR exact-source and collision audit PASS');
