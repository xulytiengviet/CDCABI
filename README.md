# CDCABI — CVNSS4.0 DeepTech Core ABI
**Long Ngo** · CDC-1.0 draft / reference 0.3.0-rc.3 (LTS candidate) · 2026-12-15

Chuẩn kỹ thuật dự án cho biểu diễn tiếng Việt, Base27, số học tam phân và giao diện mô hình có thể thay thế. Không phải tiêu chuẩn ISO, không phải ISA phần cứng, không phải mô hình đã huấn luyện.

Unicode → CVNSS oracle → structured IR → embedding → mixer (Attention / DeltaNet / RWKV / SSM) → decoder. Trit ABI được dùng bên trong các phép chiếu; JEPA và memory là module tùy chọn.

- [Đặc tả CDC-1.0](spec/CDC-1.0.md) · [ABI](spec/ABI.md) · [Kiểm chứng](spec/CONFORMANCE.md)
- [C header](include/cdcabi.h) · [C scalar reference](src/cdcabi.c) · [Python reference](reference/cdc.py)
- [Upstream và quyền](THIRD_PARTY.md) · [Machine manifest](spec/manifest.json)

## Chạy
```sh
cmake -S . -B build
cmake --build build --config Release
ctest --test-dir build -C Release --output-on-failure
python -m unittest discover -s tests -p 'test_*.py'
```
Node 22: `node adapters/cvnss.cjs /path/to/authorized/converter.js "Việt Nam ở khu vực nào?"`.
Adapter kiểm tra SHA-256 và selfTest; không tải hoặc nhúng mã bên thứ ba. Python 3.10+ và C99, không dependency runtime.

## Phạm vi
C/Python reference: B27, CRT108, T5 packing, signed INT8 dot with ternary weights; Python structured embedding, causal local attention, delta recurrence, RMSNorm, gated FFN và factorized decoder primitives. Chưa có kernel SIMD, LLM checkpoint, tokenizer âm tiết sản xuất, JEPA huấn luyện, native BitNet weight conversion hay tích hợp TritCore binary. Không công bố tốc độ/độ chính xác khi chưa đo.

## 0.2.0 — target and benchmark profiles
[Deployment spec](spec/DEPLOYMENT.md) · [CI](../../actions/workflows/targets.yml)
Packed T5 native matvec, authored Vietnamese intent classifier benchmark, external BitNet native CLI adapter, Emscripten WASM and ESP-IDF ESP32-S3 build target. CI evidence and device tests are separate. Previous v0.1 Windows/Linux/macOS run [PASS](https://github.com/xulytiengviet/CDCABI/actions/runs/49486325189). No physical MCU test or upstream BitNet model execution claimed.

## 0.3.0 / 1.0 LTS candidate
See [SDK guide](docs/SDK.md), [audit rubric](audit/rubric.json), [LTS policy proposal](governance/LTS.md), [tensor/IR](spec/TENSOR-IR.md). This repository builds local packages; it does not publish to registries or claim LTS. All ten tracks need >=90/100 and no mandatory failures. Scores are derived from job results; missing evidence is not PASS.

## RC3 synchronization candidate
[ABI freeze](spec/ABI-FREEZE.md) · [Numerical SDK parity](docs/ABI-SDK-PARITY.md) · [External corpus benchmark](docs/CORPUS-BENCHMARK.md) · [Release evidence](governance/RELEASE-EVIDENCE.md). All mandatory 90/100 gates remain. RC2 is not LTS.

[Dated audit evidence and corpus results](docs/AUDIT-STATUS.md). RC3 fixes browser fixture routing, synchronizes package metadata and documentation, and runs supply-chain verification on main. No stable release or registry publication.

## LTS freeze and acceptance dossier
[ABI contract](spec/abi-contract.json) · [Independent review and rights signoff](governance/LTS-SIGNOFF.md) · [Physical ESP evidence](docs/ESP-HARDWARE.md). Candidate technical tests do not grant independent approval.


## VCorNLP Agent SDK consumer
[Integration and scope](docs/VCORNLP-AGENT.md) · [Locked integration manifest](integrations/vcornlp-agent-abi.json) · [VCorNLP 0.5.0](https://github.com/xulytiengviet/vcornlp/tree/83c314005e0d0ca1c060fc8dd30c58678dd6296a). Consumer Wire ABI v1 is frozen; upstream CDCABI candidate and LTS/rights gates remain unchanged.
