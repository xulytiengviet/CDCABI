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
 return 0;
}
