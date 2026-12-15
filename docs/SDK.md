# CDCABI SDK candidate 0.3.0-rc.3
Native: cmake -S . -B build; cmake --build build --config Release; ctest --test-dir build -C Release; cmake --install build --prefix install --config Release. Consumers: find_package(CDCABI 0.3.0 EXACT CONFIG REQUIRED); target_link_libraries(app PRIVATE CDCABI::core). C++ header cdcabi.hpp. Shared library cdcabi_shared.
Python: python -m pip wheel . --no-deps -w dist; python -m pip install dist/cdcabi-*.whl (shell glob on POSIX). import cdcabi; cdcabi.dot([2,-3],[1,-1]) returns 5. CLI: cdc doctor; cdc pack 1,0,-1,1,0; cdc dot 8,2,5,1,3,7 1,-1,0,1,-1,1; cdc encode --oracle PATH "Việt Nam ở khu vực nào?" (requires Node and an authorized oracle file).
npm: bash runtime/wasm/package.sh; npm pack ./packages/npm. Package name candidate only, private/no publish. JS fallback and WASM backend are separate and must match golden vectors. Browser import generated module locally; no network service required.
ESP-IDF, .NET, Rust, Go, ONNX/GGUF, REST/MCP: see respective directories. No LLM inference certification from a dot-product test.
Converter is supplied by authorized user, exact hash 8137cdf0949444f5e7cec215befc9391d768701c9dafc5f93adcf3d0e58ba708; do not bundle without permission. 5.0.0 audit-safe has 23 self-tests. Canonical CVSS is many-to-one; lossless IR preserves source.

## Expanded numerical interfaces
See ABI-SDK-PARITY.md, ESP-HARDWARE.md, CORPUS-BENCHMARK.md and governance/RELEASE-EVIDENCE.md. CLI projection container: cdc convert rows.json model.cdcp --to cdc; cdc validate model.cdcp; cdc run model.cdcp 2,-3; cdc bench --n 512 --reps 25; cdc audit. No overwrite, no LLM conversion claim. Audit reports local self-test only. REST now requires token even on loopback. New CI jobs report additional evidence; stable gates are unchanged.

Package prerelease versions: npm/NuGet/Cargo/ESP-IDF 0.3.0-rc.3, Python 0.3.0rc3. CMake numeric project version stays 0.3.0; native interface stays 0x200 and legacy ABI 0x100. These are distinct version namespaces, not stable releases. Go module is source only. Browser RC3 uses explicit fixture allowlist and HTTP preflight. See AUDIT-STATUS.md for dated evidence.
