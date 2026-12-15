#ifndef CDCABI_H
#define CDCABI_H
#include <stddef.h>
#include <stdint.h>
#ifdef __cplusplus
extern "C" {
#endif
enum { CDC_OK=0, CDC_INVALID=-1, CDC_CAPACITY=-2, CDC_RANGE=-3 };
uint32_t cdc_abi_version(void);
int cdc_b27_encode(uint8_t ch, int8_t out[3]);
int cdc_b27_decode(const int8_t trits[3], uint8_t *ch);
int cdc_crt_split(uint8_t x, uint8_t *a, uint8_t *b);
int cdc_crt_join(uint8_t a, uint8_t b, uint8_t *x);
size_t cdc_t5_size(size_t n);
int cdc_t5_pack(const int8_t *trits,size_t n,uint8_t *out,size_t cap);
int cdc_t5_unpack(const uint8_t *bytes,size_t len,int8_t *out,size_t n);
int cdc_trit_dot_i8(const int8_t *x,const int8_t *w,size_t n,int32_t *out);
/* Row-major T5, stride = ceil(cols/5). Exact INT32 accumulation. */
int cdc_t5_dot_i8(const int8_t *x,const uint8_t *w,size_t len,size_t n,int32_t *out);
int cdc_t5_matvec_i8(const int8_t *x,const uint8_t *w,size_t len,size_t rows,size_t cols,int32_t *out,size_t out_cap);
#ifdef __cplusplus
}
#endif
#endif
