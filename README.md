# CDCABI — CVNSS4.0 DeepTech Core ABI
**Long Ngo** · CDC-1.0 draft / reference 0.1.0 · 2026-12-15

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
C/Python reference: B27, CRT108, T5 packing, signed INT8 dot with ternary weights; Python structured embedding, causal local attention, delta recurrence, RMSNorm, gated FFN và factorized decoder primitives. Chưa có kernel SIMD, mô hình, tokenizer âm tiết sản xuất, JEPA huấn luyện, backend native BitNet, tích hợp TritCore binary, WASM/MCU nghiệm thu. Không công bố tốc độ/độ chính xác khi chưa đo.
