type Vec=ArrayLike<number>;
export interface CDCWasm {backend:"wasm";version():{legacy:number;interface:number;capabilities:bigint;backend:string};compatible(v:number,c:bigint):boolean;base27Encode(s:string):Int8Array;base27Decode(t:Vec):string;crtSplit(x:number):number[];crtJoin(a:number,b:number):number;pack(t:Vec):Uint8Array;unpack(b:Vec,n:number):Int8Array;dot(x:Vec,w:Vec):number;packedDot(x:Vec,w:Vec):number;matvec(x:Vec,w:Vec,rows:number):Int32Array;tensorNbytes(d:number,s:number[]):bigint;tensorValidate(d:number,s:number[],b:Vec):boolean}
export function createCDC():Promise<CDCWasm>;
