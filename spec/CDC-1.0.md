# CDC-1.0 — Architecture (draft)
Normative language: MUST = bắt buộc cho profile công bố, SHOULD = khuyến nghị. Phiên bản reference 0.1.0 triển khai tập con; xem manifest.

## Mục tiêu
Tách language representation, numerical ABI, model architecture và deployment. Không ép mọi tensor thành trit. Không khẳng định CVNSS tự động giảm token hoặc ngữ nghĩa tương đương.

| ID | Module | Contract |
|---|---|---|
|01|Language|converter version/hash, canonical and ambiguity policy|
|02|Unicode|strict UTF-8, exact bytes in lossless profile|
|03|Base27|BAT-ABI/1 compatible symbol mapping|
|04|IR|versioned source, projection, oracle identifier; spans and linguistic IDs in future schema|
|05|Embedding|onset/rime/tone/collision/semantic factors; projection shape and dtype|
|06|Trit ABI|see ABI.md|
|07|Kernel|scalar oracle then optimized backend|
|08|Mixer|init, step, reset; explicit state ownership and causal behavior|
|09|Memory|exact lookup with provenance; optional semantic retrieval|
|10|JEPA|context/target encoder, predictor, anti-collapse metrics|
|11|Decoder|conditional factor heads, valid masks, raw Unicode escape|
|12|Runtime|CPU reference first; ARM/WASM/MCU separate evidence|

## Four-stage neural pipeline
1. Tokenize using validated source spans; preserve separators and unknown tokens; O/R/T/C IDs from versioned linguistic registry, never infer IDs from ASCII spelling alone. E=E_O+E_R+E_T+E_C+E_S, all d-dimensional. The registry and semantic table are learned/versioned artifacts, not supplied. Use relative or rotary positions independent of symbol phase. CRT108 is metadata, not a full syllable ID. Phase exp(2pi*i*(symbol+position)/108) alone aliases at period 108 and is not lossless.
2. Q=XWq, K=XWk, V=XWv. Ternary projection uses integer accumulators and explicit scales. Q/K/V activations need not be trits. Reference FP32/float64 oracle precedes quantized execution.
3. Full causal attention: softmax(QK^T/sqrt(dk)+mask)V. Local attention restricts j<=t and j>=t-w+1. Delta recurrence for fixed d_k,d_v: B=alpha*S; S=B+beta*(v-B*k)*k^T; y=S*q. This is simplified gated delta reference, not a faithful production GatedDeltaNet. Optional 3 recurrent : 1 local attention experimental baseline. State memory O(dv*dk) per head vs O(n*d) KV per full-attention head; time claims conditional on fixed dimensions.
4. Pre-norm residual: x'=x+Mixer(RMSNorm(x)); y=x'+FFN(RMSNorm(x')); gated FFN = (SiLU(xWg) * xWu) Wd. Decoder predicts P(O|h)P(R|O,h)P(T|O,R,h), optional collision ID; use conditional valid masks and raw escape. Do not prune arbitrary Unicode/name/number sequences without escape.

## IR and interoperability
Lossless profile keeps original UTF-8 bytes (or JSON source string if valid Unicode scalar sequence). Canonical CVSS is many-to-one. Source and projection consistency requires pinned authorized oracle. Future compact sparse recovery uses a versioned candidate order and exact exception bytes; not implemented here. Registry count must come from pinned oracle: 758 base rows, 336 patch entries, 56 ambiguity groups, 5 critical collisions reported by 5.0.0-audit-safe. Distinguish rows from linguistic inventory.
B27 symbol IDs are not token IDs or semantic vector coordinates. BaTrit raw trit text, B27 RC3 packed symbols, TritCore TCB1/TCW1 and CDC-T5 are separate formats. No implicit conversion or reinterpretation.

## Model profiles (targets only)
Pico 100K gated RNN; Micro 500K tiny RWKV; Mini 3M RWKV; Nano 10M Delta; Small 50M hybrid; Base 100M hybrid/JEPA. Actual RAM includes state, activations, scale, embedding, stack and runtime. Profile Ternary requires supported dense projection weights ternary; profile Reference allows floats. JEPA is optional objective, not an Attention replacement. Loss = token + weighted latent + collision + quant + variance (coefficients recorded); monitor effective rank, variance and downstream quality.

## Extension rules
C ABI stable only within agreed major release after freeze; 0.x may change. Wire versions explicit, no native struct serialization. Model manifest must bind tokenizer registry, oracle hash, dtype, dimensions, mixer, causality, weights, licenses, training data rights. Do not claim conformance for unimplemented modules.
