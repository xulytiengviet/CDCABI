#include "cdcabi.h"
static int valid(int8_t t){return t>=-1 && t<=1;}
uint32_t cdc_abi_version(void){return UINT32_C(0x00000100);}
int cdc_b27_encode(uint8_t ch,int8_t out[3]){
    int d;
    if(!out)return CDC_INVALID;
    if(ch>=97 && ch<=122)d=ch-97;else if(ch==32)d=26;else return CDC_RANGE;
    out[0]=(int8_t)(d/9-1);out[1]=(int8_t)((d%9)/3-1);out[2]=(int8_t)(d%3-1);
    return CDC_OK;
}
int cdc_b27_decode(const int8_t t[3],uint8_t *ch){
    if(!t||!ch)return CDC_INVALID;
    if(!valid(t[0])||!valid(t[1])||!valid(t[2]))return CDC_RANGE;
    int d=9*(t[0]+1)+3*(t[1]+1)+t[2]+1;
    *ch=(uint8_t)(d==26?32:97+d);return CDC_OK;
}
int cdc_crt_split(uint8_t x,uint8_t *a,uint8_t *b){
    if(!a||!b||a==b)return CDC_INVALID;
    if(x>=108)return CDC_RANGE;
    *a=x%4;*b=x%27;return CDC_OK;
}
int cdc_crt_join(uint8_t a,uint8_t b,uint8_t *x){
    if(!x)return CDC_INVALID;
    if(a>=4||b>=27)return CDC_RANGE;
    *x=(uint8_t)((81*a+28*b)%108);return CDC_OK;
}
size_t cdc_t5_size(size_t n){return n/5+(n%5!=0);}
int cdc_t5_pack(const int8_t *t,size_t n,uint8_t *out,size_t cap){
    if(!t||!out)return CDC_INVALID;
    if(cap<cdc_t5_size(n))return CDC_CAPACITY;
    for(size_t i=0;i<n;i++)if(!valid(t[i]))return CDC_RANGE;
    size_t i=0,j=0;
    while(i<n){unsigned v=0;for(unsigned k=0;k<5;k++){v*=3;if(i<n)v+=(unsigned)(t[i++]+1);}out[j++]=(uint8_t)v;}
    return CDC_OK;
}
int cdc_t5_unpack(const uint8_t *b,size_t len,int8_t *out,size_t n){
    if(!b||!out)return CDC_INVALID;
    if(len!=cdc_t5_size(n))return CDC_CAPACITY;
    for(size_t i=0;i<len;i++)if(b[i]>242)return CDC_RANGE;
    if(n%5){unsigned p=1;for(size_t k=n%5;k<5;k++)p*=3;if(b[len-1]%p)return CDC_RANGE;}
    size_t j=0;
    for(size_t i=0;i<len;i++){unsigned v=b[i],p=81;for(unsigned k=0;k<5&&j<n;k++){out[j++]=(int8_t)((int)(v/p)-1);v%=p;p/=3;}}
    return CDC_OK;
}
int cdc_trit_dot_i8(const int8_t *x,const int8_t *w,size_t n,int32_t *out){
    if(!x||!w||!out)return CDC_INVALID;
    if(n>16777215u)return CDC_RANGE;
    int32_t s=0;
    for(size_t i=0;i<n;i++){if(!valid(w[i]))return CDC_RANGE;if(w[i]==1)s+=x[i];else if(w[i]==-1)s-=x[i];}
    *out=s;return CDC_OK;
}

static int packed_valid(const uint8_t *w,size_t n){
    size_t len=cdc_t5_size(n);
    for(size_t i=0;i<len;i++)if(w[i]>242)return 0;
    if(n%5){unsigned p=1;for(size_t k=n%5;k<5;k++)p*=3;if(w[len-1]%p)return 0;}
    return 1;
}
static int32_t packed_dot(const int8_t *x,const uint8_t *w,size_t n){
    int32_t s=0;size_t j=0;
    for(size_t i=0;i<cdc_t5_size(n);i++){
        unsigned v=w[i],p=81;
        for(unsigned k=0;k<5&&j<n;k++,j++,p/=3){
            unsigned d=v/p;v%=p;
            if(d==2)s+=x[j];else if(d==0)s-=x[j];
        }
    }
    return s;
}
int cdc_t5_dot_i8(const int8_t *x,const uint8_t *w,size_t len,size_t n,int32_t *out){
    if(!x||!w||!out)return CDC_INVALID;
    if(n>16777215u)return CDC_RANGE;
    if(len!=cdc_t5_size(n))return CDC_CAPACITY;
    if(!packed_valid(w,n))return CDC_RANGE;
    *out=packed_dot(x,w,n);return CDC_OK;
}
int cdc_t5_matvec_i8(const int8_t *x,const uint8_t *w,size_t len,size_t rows,size_t cols,int32_t *out,size_t cap){
    if(!x||!w||!out||!rows||!cols)return CDC_INVALID;
    if(cols>16777215u)return CDC_RANGE;
    size_t stride=cdc_t5_size(cols);
    if(rows>SIZE_MAX/stride||rows>SIZE_MAX/sizeof(*out))return CDC_RANGE;
    if(len!=rows*stride||cap<rows)return CDC_CAPACITY;
    for(size_t i=0;i<rows;i++)if(!packed_valid(w+i*stride,cols))return CDC_RANGE;
    for(size_t i=0;i<rows;i++)out[i]=packed_dot(x,w+i*stride,cols);
    return CDC_OK;
}

uint32_t cdc_get_interface_version(void){return UINT32_C(0x00000200);}
uint64_t cdc_get_capabilities(void){return CDC_CAP_B27|CDC_CAP_CRT108|CDC_CAP_T5|CDC_CAP_DOT_I8|CDC_CAP_PACKED_MATVEC|CDC_CAP_DISCOVERY;}
int cdc_is_compatible(uint32_t minimum,uint64_t required){
    uint32_t v=cdc_get_interface_version();
    return (minimum>>16)==(v>>16)&&minimum<=v&&(required&~cdc_get_capabilities())==0;
}
const char *cdc_get_backend(void){return "scalar-c99";}
