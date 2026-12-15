#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
mkdir -p build/wasm
emcc src/cdcabi.c -Iinclude -O3 -sMODULARIZE=1 -sEXPORT_NAME=createCDC -sENVIRONMENT=web,node -sSINGLE_FILE=1 -sEXPORTED_FUNCTIONS='["_malloc","_free","_cdc_b27_encode","_cdc_b27_decode","_cdc_crt_split","_cdc_crt_join","_cdc_t5_pack","_cdc_t5_unpack","_cdc_t5_dot_i8","_cdc_t5_matvec_i8","_cdc_abi_version"]' -o build/wasm/cdcabi.js
cp build/wasm/cdcabi.js build/wasm/cdcabi.cjs
cp runtime/wasm/smoke.cjs build/wasm/smoke.cjs
node build/wasm/smoke.cjs
