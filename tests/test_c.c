#include "cdcabi.h"
#include <stdio.h>
#include <string.h>
#define CHECK(x) do {if(!(x)){fprintf(stderr,"failed line %d\n",__LINE__);return 1;}}while(0)
int main(void){
    int8_t t[5],u[5];uint8_t b[2],ch,a,r,x;
    CHECK(cdc_abi_version()==0x100);
    for(unsigned i=0;i<27;i++){ch=(uint8_t)(i==26?32:97+i);CHECK(cdc_b27_encode(ch,t)==0);CHECK(cdc_b27_decode(t,&x)==0&&x==ch);}
    for(unsigned i=0;i<108;i++){CHECK(cdc_crt_split((uint8_t)i,&a,&r)==0);CHECK(cdc_crt_join(a,r,&x)==0&&x==i);}
    for(unsigned i=0;i<243;i++){b[0]=(uint8_t)i;CHECK(cdc_t5_unpack(b,1,t,5)==0);CHECK(cdc_t5_pack(t,5,b+1,1)==0&&b[1]==i);}
    for(size_t n=1;n<=5;n++){for(size_t i=0;i<n;i++)t[i]=(int8_t)((int)(i%3)-1);CHECK(cdc_t5_pack(t,n,b,1)==0);CHECK(cdc_t5_unpack(b,1,u,n)==0&&!memcmp(t,u,n));}
    b[0]=243;CHECK(cdc_t5_unpack(b,1,u,5)==CDC_RANGE);
    b[0]=1;CHECK(cdc_t5_unpack(b,1,u,1)==CDC_RANGE);
    CHECK(cdc_b27_encode('A',t)==CDC_RANGE);
    CHECK(cdc_crt_join(4,0,&x)==CDC_RANGE);
    int8_t v[]={8,2,5,1,3,7},w[]={1,-1,0,1,-1,1};int32_t out=0;
    CHECK(cdc_trit_dot_i8(v,w,6,&out)==0&&out==11);
    w[0]=2;CHECK(cdc_trit_dot_i8(v,w,6,&out)==CDC_RANGE&&out==11);
    puts("CDC scalar reference OK");return 0;
}
