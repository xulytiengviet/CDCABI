'use strict';
const fs=require('node:fs'),crypto=require('node:crypto'),vm=require('node:vm');
const SHA='8137cdf0949444f5e7cec215befc9391d768701c9dafc5f93adcf3d0e58ba708';
function loadOracle(path){
 const bytes=fs.readFileSync(path);
 if(crypto.createHash('sha256').update(bytes).digest('hex')!==SHA)throw Error('oracle hash mismatch');
 const context=vm.createContext({module:{exports:{}}});
 vm.runInContext(bytes.toString('utf8'),context,{timeout:5000});
 const oracle=context.module.exports;
 if(oracle.VERSION!=='5.0.0-audit-safe'||!oracle.selfTest().ok)throw Error('oracle self-test failed');
 return oracle;
}
function encode(oracle,source){
 if(typeof source!=='string'||Buffer.from(source,'utf8').toString('utf8')!==source)throw Error('invalid Unicode scalar sequence');
 const cvss=oracle.fromCqn(source).cvss;
 return {schema:'cdc-ir/0.1',oracle_sha256:SHA,mode:'lossless-source',source,cvss};
}
function decode(oracle,ir){
 if(!ir||ir.schema!=='cdc-ir/0.1'||ir.oracle_sha256!==SHA||ir.mode!=='lossless-source')throw Error('bad IR');
 if(encode(oracle,ir.source).cvss!==ir.cvss)throw Error('projection mismatch');
 return ir.source;
}
module.exports={loadOracle,encode,decode};
if(require.main===module){const [path,source]=process.argv.slice(2);const oracle=loadOracle(path);const ir=encode(oracle,source);console.log(JSON.stringify(ir,null,2));if(decode(oracle,ir)!==source)process.exitCode=1;}
