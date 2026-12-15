'use strict';
const fs=require('node:fs');
const {loadOracle,encode,decode}=require('./cvnss.cjs');
const oracle=loadOracle(process.argv[2]);
const input=JSON.parse(fs.readFileSync(0,'utf8'));
if(!Array.isArray(input)||input.length>100000)throw Error('expected array <=100000');
const result=input.map(s=>{const ir=encode(oracle,s);if(decode(oracle,ir)!==s)throw Error('roundtrip');return ir.cvss;});
process.stdout.write(JSON.stringify(result));
