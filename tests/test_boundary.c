#include "cdcabi.h"
#include <stdio.h>
#define CHECK(x) do{if(!(x)){fprintf(stderr,"line %d\n",__LINE__);return 1;}}while(0)
int main(void){
 int8_t x[5]={-128,127,0,1,-1},w[5]={-1,1,0,1,-1},u[5]={9,9,9,9,9};uint8_t p=255;int32_t y=55;
 CHECK(cdc_get_interface_version()==0x200);
 CHECK(cdc_is_compatible(0x100,CDC_CAP_T5));CHECK(!cdc_is_compatible(0x300,0));CHECK(!cdc_is_compatible(0x200,UINT64_C(1)<<63));
 CHECK(cdc_t5_pack(w,5,&p,1)==0);
 CHECK(cdc_t5_dot_i8(x,&p,1,5,&y)==0&&y==257);
 CHECK(cdc_t5_dot_i8(x,&p,1,16777216u,&y)==CDC_RANGE&&y==257);
 CHECK(cdc_t5_matvec_i8(x,&p,1,SIZE_MAX,5,&y,1)==CDC_RANGE&&y==257);
 CHECK(cdc_t5_unpack(&p,0,u,5)==CDC_CAPACITY&&u[0]==9);
 p=243;CHECK(cdc_t5_unpack(&p,1,u,5)==CDC_RANGE&&u[4]==9);
 CHECK(cdc_t5_pack(w,0,&p,0)==0&&p==243);
 CHECK(cdc_trit_dot_i8(x,w,0,&y)==0&&y==0);
 CHECK(cdc_trit_dot_i8(NULL,w,1,&y)==CDC_INVALID&&y==0);
 uint64_t shape[]={2,6},bytes=99;
 uint8_t t5[]={196,0,196,0};
 CHECK(cdc_get_capabilities()&CDC_CAP_TENSOR_LAYOUT);
 CHECK(cdc_tensor_nbytes(CDC_DTYPE_T5,shape,2,&bytes)==0&&bytes==4);
 CHECK(cdc_tensor_validate(CDC_DTYPE_T5,shape,2,t5,4)==0);
 t5[3]=1;CHECK(cdc_tensor_validate(CDC_DTYPE_T5,shape,2,t5,4)==CDC_RANGE);
 CHECK(cdc_tensor_validate(CDC_DTYPE_I8,shape,2,t5,4)==CDC_CAPACITY);
 CHECK(cdc_tensor_nbytes(CDC_DTYPE_F32,shape,2,&bytes)==0&&bytes==48);
 uint64_t bad[]={UINT64_MAX,2};CHECK(cdc_tensor_nbytes(CDC_DTYPE_I8,bad,2,&bytes)==CDC_RANGE&&bytes==48);
 CHECK(cdc_tensor_nbytes(CDC_DTYPE_F32,bad,1,&bytes)==CDC_RANGE&&bytes==48);
 CHECK(cdc_tensor_nbytes(CDC_DTYPE_T5,bad,0,&bytes)==CDC_INVALID&&bytes==48);
 return 0;
}
