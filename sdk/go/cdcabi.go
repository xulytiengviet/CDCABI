package cdcabi
/*
#cgo CFLAGS: -I${SRCDIR}/../../include
#cgo LDFLAGS: -L${SRCDIR}/../../build -lcdcabi
#include "cdcabi.h"
*/
import "C"
import "fmt"
import "unsafe"
func Dot(x,w []int8)(int32,error){
 if len(x)!=len(w){return 0,fmt.Errorf("shape")}
 n:=len(x);if n==0{x=[]int8{0};w=[]int8{0}}
 var y C.int32_t
 s:=C.cdc_trit_dot_i8((*C.int8_t)(unsafe.Pointer(&x[0])),(*C.int8_t)(unsafe.Pointer(&w[0])),C.size_t(n),&y)
 if s!=0{return 0,fmt.Errorf("CDC status %d",s)}
 return int32(y),nil
}
