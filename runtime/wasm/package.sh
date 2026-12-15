#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
exports='["_malloc","_free","_cdc_trit_dot_i8","_cdc_t5_dot_i8","_cdc_abi_version"]'
emcc src/cdcabi.c -Iinclude -O3 -sMODULARIZE=1 -sEXPORT_NAME=createCDC -sENVIRONMENT=node -sSINGLE_FILE=1 -sALLOW_MEMORY_GROWTH=1 -sEXPORTED_FUNCTIONS="$exports" -o packages/npm/cdcabi.js
mv packages/npm/cdcabi.js packages/npm/cdcabi.cjs
emcc src/cdcabi.c -Iinclude -O3 -sMODULARIZE=1 -sEXPORT_ES6=1 -sENVIRONMENT=web,worker -sSINGLE_FILE=1 -sALLOW_MEMORY_GROWTH=1 -sEXPORTED_FUNCTIONS="$exports" -o packages/npm/cdc-browser.mjs
