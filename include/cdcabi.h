#ifndef CDCABI_H
#define CDCABI_H
#include <stddef.h>
#include <stdint.h>
#if defined(_WIN32)
#define CDC_CALL __cdecl
#else
#define CDC_CALL
#endif
#ifdef __cplusplus
extern "C" {
#endif
enum { CDC_OK=0, CDC_INVALID=-1, CDC_CAPACITY=-2, CDC_RANGE=-3 };
uint32_t CDC_CALL cdc_abi_version(void);
int CDC_CALL cdc_b27_encode(uint8_t ch, int8_t out[3]);
int CDC_CALL cdc_b27_decode(const int8_t trits[3], uint8_t *ch);
int CDC_CALL cdc_crt_split(uint8_t x, uint8_t *a, uint8_t *b);
int CDC_CALL cdc_crt_join(uint8_t a, uint8_t b, uint8_t *x);
size_t CDC_CALL cdc_t5_size(size_t n);
int CDC_CALL cdc_t5_pack(const int8_t *trits,size_t n,uint8_t *out,size_t cap);
int CDC_CALL cdc_t5_unpack(const uint8_t *bytes,size_t len,int8_t *out,size_t n);
int CDC_CALL cdc_trit_dot_i8(const int8_t *x,const int8_t *w,size_t n,int32_t *out);
/* Row-major T5, stride = ceil(cols/5). Exact INT32 accumulation. */
int CDC_CALL cdc_t5_dot_i8(const int8_t *x,const uint8_t *w,size_t len,size_t n,int32_t *out);
int CDC_CALL cdc_t5_matvec_i8(const int8_t *x,const uint8_t *w,size_t len,size_t rows,size_t cols,int32_t *out,size_t out_cap);
/* Additive discovery API; legacy cdc_abi_version remains 0.1.0. */
#define CDC_CAP_B27 UINT64_C(1)
#define CDC_CAP_CRT108 UINT64_C(2)
#define CDC_CAP_T5 UINT64_C(4)
#define CDC_CAP_DOT_I8 UINT64_C(8)
#define CDC_CAP_PACKED_MATVEC UINT64_C(16)
#define CDC_CAP_DISCOVERY UINT64_C(32)
#define CDC_CAP_TENSOR_LAYOUT UINT64_C(64)
uint32_t CDC_CALL cdc_get_interface_version(void);
uint64_t CDC_CALL cdc_get_capabilities(void);
int CDC_CALL cdc_is_compatible(uint32_t minimum,uint64_t required);
const char * CDC_CALL cdc_get_backend(void);
/* Contiguous row-major layout; rank 1..8; positive extents; no native struct on wire. */
enum {CDC_DTYPE_I8=1, CDC_DTYPE_I32=2, CDC_DTYPE_F32=3, CDC_DTYPE_T5=4};
int CDC_CALL cdc_tensor_nbytes(uint32_t dtype,const uint64_t *shape,uint32_t rank,uint64_t *out);
int CDC_CALL cdc_tensor_validate(uint32_t dtype,const uint64_t *shape,uint32_t rank,const uint8_t *data,size_t len);
#ifdef __cplusplus
}
#endif
#endif
