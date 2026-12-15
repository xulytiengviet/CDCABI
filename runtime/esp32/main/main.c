#include "cdcabi.h"
#include "esp_log.h"
#include "esp_system.h"
#include <stdlib.h>
void app_main(void){
 const int8_t x[]={8,2,5,1,3,7},w[]={1,-1,0,1,-1,1};
 uint8_t p[2];int32_t y=0;
 if(cdc_t5_pack(w,6,p,2)||cdc_t5_dot_i8(x,p,2,6,&y)||y!=11){ESP_LOGE("CDC","FAIL");abort();}
 ESP_LOGI("CDC","PASS packed dot=%ld free_heap=%lu",(long)y,(unsigned long)esp_get_free_heap_size());
}
