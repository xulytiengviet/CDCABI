import create from "./cdc-browser.mjs";
import {bind} from "./wasm-wrap.mjs";
export async function createCDC(){return bind(await create());}
