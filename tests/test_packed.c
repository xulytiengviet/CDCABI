#include "cdcabi.h"
#include <stdio.h>
#include <stdint.h>
#define CHECK(x) do{if(!(x)){fprintf(stderr,"failure %d\n",__LINE__);return 1;}}while(0)
int main(void){
 int8_t x[11]={-128,127,0,3,-4,5,6,-7,8,9,-10},w[11];uint8_t p[6];int32_t a,b,out[2]={42,42};
 for(size_t n=1;n<=11;n++)for(unsigned z=0;z<243;z++){
   unsigned q=z;for(size_t i=0;i<n;i++){w[i]=(int8_t)((int)(q%3)-1);q=q/3;}
   CHECK(cdc_t5_pack(w,n,p,sizeof p)==0);
   CHECK(cdc_trit_dot_i8(x,w,n,&a)==0);
   CHECK(cdc_t5_dot_i8(x,p,cdc_t5_size(n),n,&b)==0&&a==b);
 }
 CHECK(cdc_t5_pack(w,11,p,3)==0);CHECK(cdc_t5_pack(w,11,p+3,3)==0);
 CHECK(cdc_t5_matvec_i8(x,p,6,2,11,out,2)==0&&out[0]==out[1]&&out[0]==b);
 p[5]=255;out[0]=out[1]=42;
 CHECK(cdc_t5_matvec_i8(x,p,6,2,11,out,2)==CDC_RANGE&&out[0]==42&&out[1]==42);
 CHECK(cdc_t5_dot_i8(x,p,1,11,&b)==CDC_CAPACITY);
 puts("CDC packed reference OK");return 0;
}
