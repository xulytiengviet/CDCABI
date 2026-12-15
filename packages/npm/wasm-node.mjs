import create from "./cdcabi.cjs";
import {bind} from "./wasm-wrap.mjs";
export async function createCDC(){return bind(await create());}
