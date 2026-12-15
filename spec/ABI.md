# CDC ABI reference 0.1
All calls return 0 OK or negative status. Caller owns memory, no allocation in C. Pointers required even for length 0 except no read/write of elements; buffers must not overlap. Size arguments are size_t, lengths in elements except packed byte capacity. Error outputs unchanged. C99 extern C compatible. No struct layout on wire.

## B27 / CRT
Alphabet ASCII lowercase a-z then space (ID 26). For d in 0..26, MSB-first tryte t0,t1,t2 = floor(d/9)-1, floor(d%9/3)-1, d%3-1. Balanced value d-13. ASCII uppercase and other bytes rejected. CRT x in 0..107 -> a=x%4, b=x%27; x=(81*a+28*b)%108. All residues mathematically valid; linguistic subset must be declared separately.

## CDC-T5 packing
A group of up to five trits, ordered MSB-first, digits t+1, stored in one unsigned byte in base 3. Last group padded with trit -1 (digit 0); total trit count supplied separately. 0..242 valid, 243..255 invalid. Reject wrong byte length or nonzero padding digits. Empty sequence has length 0. This is weights packing, not B27 RC3 symbol packing. Example [+1,0,-1,+1,0] -> 196. 1.6 bits/trit excluding padding/metadata. 2-bit layout is a separate future profile.

## Dot
Signed activations int8 -128..127 and trits -1..1. Sum exact in int32; n<=16777215 guarantees no overflow. Quantized real output = activation scale * weight scale * sum; scale positive finite. No claim that scalar unpacking outperforms SIMD; benchmark end-to-end. C input weights are unpacked trits. Norm/gates/state may use floating point.

## Interop
C statuses CDC_OK=0, CDC_INVALID=-1, CDC_CAPACITY=-2, CDC_RANGE=-3. cdc_abi_version returns 0x00000100 (major/minor/patch encoded 16/8/0 bits).

## Additive packed kernels (reference 0.2)
cdc_t5_dot_i8 and cdc_t5_matvec_i8 consume canonical CDC-T5 directly. Row stride ceil(cols/5); len exactly rows*stride; positive rows/cols for matvec. out_cap in int32 elements. Validate all rows before output. ABI version query remains 0.1 for original compatible contract; package version 0.2 identifies extension. No SIMD or upstream GGUF compatibility claim.

## Discovery extension (0.3 SDK candidate)
The legacy version function remains unchanged. The interface version 0x00000200 identifies the additive function set. Capability bits are stable within this candidate line; compatibility requires equal major, sufficient minor/patch, and required mask subset. Backend string is static immutable storage; no free. C and C++ SDK use C99 scalar reference. ABI 1.0 is not frozen. Cross-compiler binary compatibility and long-term symbol compatibility must be audited before LTS.

Tensor layout extension: CDC_CAP_TENSOR_LAYOUT=64. dtype numeric IDs I8=1, I32=2, F32=3, T5=4. rank uint32 1..8; extents uint64 positive. All products checked; byte count uint64 output, unchanged on error. cdc_tensor_validate rejects wrong length, invalid T5 bytes and noncanonical padding per last-axis row. Dense content not validated beyond length. No struct serialization, caller owns memory.
