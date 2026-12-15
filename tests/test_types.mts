import {pack,dot,base27Encode} from "@cdcabi/core";
import {createCDC} from "@cdcabi/core/wasm";
const a:Int8Array=base27Encode("abc");const p:Uint8Array=pack(a);const n:number=dot(a,a);
const w=await createCDC();const y:number=w.packedDot(a,p);console.log(n,y);
