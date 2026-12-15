# Audit evidence snapshot — 2026-12-15
Status: NOT LTS. Evidence below is historical, not RC3 certification.
RC2 main commit 42a593d321f7d8b571601642b759da44162a0c22:
- https://github.com/xulytiengviet/CDCABI/actions/runs/49499258945 — native four-platform jobs, sanitizers, old Linux client, Rust/Go, REST/MCP, interop, console .NET x64/x86/ARM64, corpus job confirmed successful at snapshot; complete run still pending.
- Browser fixture rejected underscore in wasm_vectors.mjs, causing HTTP module fetch failure. RC3 routes only explicit known files, verifies HTTP status/MIME and rejects unrelated files. Browser conformance remains pending.
- https://github.com/xulytiengviet/CDCABI/actions/runs/49495475455 — RC2 branch candidate SBOM/provenance verification success; not full release supply chain.
- https://github.com/xulytiengviet/CDCABI/actions/runs/49495287342 — real BitNet native inference timeout; no inference PASS.
## External-source corpus measurements
UD Vietnamese-VTB: 20,215 train tokens, 11,692 test tokens. Unicode accuracy 0.8229558672596647, macro F1 0.7049613815423716, vocab 3398, OOV 1506, test bytes 61980. CVNSS accuracy 0.8229558672596647, macro F1 0.704658733284998, vocab 3397, OOV 1504, test bytes 49188.
Vcorplus first 1000 eligible held-out records: Unicode bytes 163900, projected CVSS bytes 136843, conversion time 0.162866261 s on this CI runner. Source-retaining metadata not counted. These are lexical baseline and representation metrics, not contextual NLP/LLM or independent human review. See corpus protocol and exact source commits in CORPUS-BENCHMARK.md.
## Gates remaining
Registry control and distribution rights, full multi-RID package and WinForms, physical ESP power/timing, BitNet inference, arbitrary model conversion, full remote services security, cross-platform SDK parity, independent audit, ABI freeze and LTS support approval. Do not credit partial evidence as full mandatory gate.

## RC3 verified browser update
Run 49499816455: Chromium base (152387123741), full Chromium (152387123963), Chrome (152387123489), Edge (152387123817), Firefox (152387123805), npm/WASM (152387123488) succeeded. WebKit and aggregate audit were not yet verified in this snapshot. The earlier job 152385235051 failed dynamic import of wasm_vectors.mjs; it is historical and cannot be repaired by rerunning that old commit. RC3 supply-chain run 49499816470 succeeded. New candidate ABI and hardware evidence tooling does not grant external signoff. BitNet diagnostic retry uses bounded execution, verbose logs, two threads, smaller batches, 600s per attempt and optional no-mmap fallback; positive decode eval count plus output required. No successful real inference yet verified.
