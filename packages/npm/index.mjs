export const ALPHABET="abcdefghijklmnopqrstuvwxyz ";
export const MAX_DOT=16777215;
function ints(a,lo,hi){const v=Array.from(a);if(v.some(x=>!Number.isInteger(x)||x<lo||x>hi))throw new RangeError("integer range");return v;}
export function base27Encode(s){if(typeof s!=="string")throw new TypeError("text");return Int8Array.from(Array.from(s).flatMap(c=>{let d=ALPHABET.indexOf(c);if(d<0)throw new RangeError("symbol");return [Math.floor(d/9)-1,Math.floor(d%9/3)-1,d%3-1];}));}
export function base27Decode(a){let t=ints(a,-1,1);if(t.length%3)throw new RangeError("tryte");let s="";for(let i=0;i<t.length;i+=3)s+=ALPHABET[9*(t[i]+1)+3*(t[i+1]+1)+t[i+2]+1];return s;}
export function pack(a){const t=ints(a,-1,1),b=new Uint8Array(Math.ceil(t.length/5));for(let i=0;i<b.length;i++){let v=0;for(let j=0;j<5;j++)v=v*3+(i*5+j<t.length?t[i*5+j]+1:0);b[i]=v;}return b;}
export function unpack(data,n){const b=ints(data,0,242);if(!Number.isSafeInteger(n)||n<0||b.length!==Math.ceil(n/5))throw new RangeError("length");const t=new Int8Array(n);for(let i=0;i<b.length;i++)for(let j=0;j<5;j++){const d=Math.floor(b[i]/3**(4-j))%3;if(i*5+j<n)t[i*5+j]=d-1;else if(d!==0)throw new RangeError("padding");}return t;}
export function dot(x,w){const a=ints(x,-128,127),b=ints(w,-1,1);if(a.length!==b.length||a.length>MAX_DOT)throw new RangeError("shape");return a.reduce((s,v,i)=>s+v*b[i],0);}
export function packedDot(x,w){return dot(x,unpack(w,x.length));}
export function encode(source,oracle){if(typeof source!=="string"||typeof oracle?.fromCqn!=="function"||oracle.VERSION!=="5.0.0-audit-safe")throw new TypeError("source/oracle");if(Array.from(source).some(c=>c.length===1&&c.charCodeAt(0)>=0xd800&&c.charCodeAt(0)<=0xdfff))throw new RangeError("Unicode scalar");return {schema:"cdc-ir-preview/0.1",oracle_sha256:null,mode:"lossless-source",source,cvss:oracle.fromCqn(source).cvss};}
// Caller must verify oracle bytes before loading; version string alone is not provenance.
