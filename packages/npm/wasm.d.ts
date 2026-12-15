export interface CDCWasm {backend:"wasm";dot(x:ArrayLike<number>,w:ArrayLike<number>):number;packedDot(x:ArrayLike<number>,w:ArrayLike<number>):number}
export function createCDC():Promise<CDCWasm>;
