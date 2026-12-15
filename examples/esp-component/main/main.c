#include "cdcabi.h"
#include "esp_log.h"
#include "esp_system.h"
#include "esp_timer.h"
#include "esp_heap_caps.h"
#include <stdlib.h>
#include <stdint.h>
void app_main(void){
 static int8_t x[512],w[512];static uint8_t p[103];int32_t y=0,expected=0;
 for(unsigned i=0;i<512;i++){x[i]=(int8_t)((int)(i*71u%256u)-128);w[i]=(int8_t)((int)(i%3u)-1);expected+=(int32_t)x[i]*w[i];}
 if(cdc_t5_pack(w,512,p,sizeof p)||cdc_t5_dot_i8(x,p,sizeof p,512,&y)||y!=expected)abort();
 uint32_t before=esp_get_free_heap_size();int64_t start=esp_timer_get_time();volatile int32_t sink=0;
 for(unsigned i=0;i<1000;i++){if(cdc_t5_dot_i8(x,p,sizeof p,512,&y)||y!=expected)abort();sink=y;}
 int64_t elapsed=esp_timer_get_time()-start;uint32_t after=esp_get_free_heap_size();
 ESP_LOGI("CDC","CDC_MEASURE {\"n\":512,\"iterations\":1000,\"dot\":%ld,\"elapsed_us\":%lld,\"heap_before\":%lu,\"heap_after\":%lu,\"min_heap\":%lu}",(long)sink,(long long)elapsed,(unsigned long)before,(unsigned long)after,(unsigned long)esp_get_minimum_free_heap_size());
}
