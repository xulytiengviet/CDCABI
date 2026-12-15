#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
exports='["_malloc","_free","_cdc_abi_version","_cdc_b27_encode","_cdc_b27_decode","_cdc_crt_split","_cdc_crt_join","_cdc_t5_size","_cdc_t5_pack","_cdc_t5_unpack","_cdc_trit_dot_i8","_cdc_t5_dot_i8","_cdc_t5_matvec_i8","_cdc_get_interface_version","_cdc_get_capabilities","_cdc_is_compatible","_cdc_get_backend","_cdc_tensor_nbytes","_cdc_tensor_validate"]'
emcc src/cdcabi.c -Iinclude -O3 -sMODULARIZE=1 -sEXPORT_NAME=createCDC -sENVIRONMENT=node -sSINGLE_FILE=1 -sALLOW_MEMORY_GROWTH=1 -sWASM_BIGINT=1 -sEXPORTED_FUNCTIONS="$exports" -o packages/npm/cdcabi.js
mv packages/npm/cdcabi.js packages/npm/cdcabi.cjs
emcc src/cdcabi.c -Iinclude -O3 -sMODULARIZE=1 -sEXPORT_ES6=1 -sENVIRONMENT=web,worker -sSINGLE_FILE=1 -sALLOW_MEMORY_GROWTH=1 -sWASM_BIGINT=1 -sEXPORTED_FUNCTIONS="$exports" -o packages/npm/cdc-browser.mjs
