package cdcabi
/*
#cgo CFLAGS: -I${SRCDIR}/../../include
#cgo LDFLAGS: -L${SRCDIR}/../../build -lcdcabi
#include "cdcabi.h"
*/
import "C"
import("fmt";"unsafe")
func status(s C.int)error{if s!=0{return fmt.Errorf("CDC status %d",s)};return nil}
func ip(a []int8)*C.int8_t{return (*C.int8_t)(unsafe.Pointer(&a[0]))}
func bp(a []byte)*C.uint8_t{return (*C.uint8_t)(unsafe.Pointer(&a[0]))}
func in(a []int8)[]int8{if len(a)==0{return []int8{0}};return a}
func bn(a []byte)[]byte{if len(a)==0{return []byte{0}};return a}
func Version()(uint32,uint32,uint64){return uint32(C.cdc_abi_version()),uint32(C.cdc_get_interface_version()),uint64(C.cdc_get_capabilities())}
func Compatible(v uint32,c uint64)bool{return C.cdc_is_compatible(C.uint32_t(v),C.uint64_t(c))!=0}
func Base27Encode(s string)([]int8,error){if len(s)>int(^uint(0)>>1)/3{return nil,fmt.Errorf("size")};r:=make([]int8,len(s)*3);for i:=0;i<len(s);i++{if e:=status(C.cdc_b27_encode(C.uint8_t(s[i]),ip(r[3*i:])));e!=nil{return nil,e}};return r,nil}
func Base27Decode(t []int8)(string,error){if len(t)%3!=0{return "",fmt.Errorf("shape")};r:=make([]byte,len(t)/3);for i:=range r{if e:=status(C.cdc_b27_decode(ip(t[3*i:]),bp(r[i:])));e!=nil{return "",e}};return string(r),nil}
func CRTSplit(x uint8)(uint8,uint8,error){var a,b C.uint8_t;e:=status(C.cdc_crt_split(C.uint8_t(x),&a,&b));return uint8(a),uint8(b),e}
func CRTJoin(a,b uint8)(uint8,error){var x C.uint8_t;e:=status(C.cdc_crt_join(C.uint8_t(a),C.uint8_t(b),&x));return uint8(x),e}
func Pack(t []int8)([]byte,error){n:=int(C.cdc_t5_size(C.size_t(len(t))));r:=make([]byte,n);e:=status(C.cdc_t5_pack(ip(in(t)),C.size_t(len(t)),bp(bn(r)),C.size_t(n)));return r,e}
func Unpack(b []byte,n int)([]int8,error){if n<0||int(C.cdc_t5_size(C.size_t(n)))!=len(b){return nil,fmt.Errorf("shape")};r:=make([]int8,n);e:=status(C.cdc_t5_unpack(bp(bn(b)),C.size_t(len(b)),ip(in(r)),C.size_t(n)));return r,e}
func Dot(x,w []int8)(int32,error){if len(x)!=len(w){return 0,fmt.Errorf("shape")};var y C.int32_t;e:=status(C.cdc_trit_dot_i8(ip(in(x)),ip(in(w)),C.size_t(len(x)),&y));return int32(y),e}
func PackedDot(x []int8,w []byte)(int32,error){var y C.int32_t;e:=status(C.cdc_t5_dot_i8(ip(in(x)),bp(bn(w)),C.size_t(len(w)),C.size_t(len(x)),&y));return int32(y),e}
func Matvec(x []int8,w []byte,rows int)([]int32,error){if rows<=0||len(x)==0||len(x)>16777215{return nil,fmt.Errorf("shape")};stride:=int(C.cdc_t5_size(C.size_t(len(x))));if len(w)%stride!=0||len(w)/stride!=rows{return nil,fmt.Errorf("shape")};r:=make([]int32,rows);e:=status(C.cdc_t5_matvec_i8(ip(x),bp(w),C.size_t(len(w)),C.size_t(rows),C.size_t(len(x)),(*C.int32_t)(unsafe.Pointer(&r[0])),C.size_t(rows)));return r,e}
func TensorNbytes(dtype uint32,shape []uint64)(uint64,error){if len(shape)<1||len(shape)>8{return 0,fmt.Errorf("rank")};var n C.uint64_t;e:=status(C.cdc_tensor_nbytes(C.uint32_t(dtype),(*C.uint64_t)(unsafe.Pointer(&shape[0])),C.uint32_t(len(shape)),&n));return uint64(n),e}
func TensorValidate(dtype uint32,shape []uint64,b []byte)error{if len(shape)<1||len(shape)>8{return fmt.Errorf("rank")};return status(C.cdc_tensor_validate(C.uint32_t(dtype),(*C.uint64_t)(unsafe.Pointer(&shape[0])),C.uint32_t(len(shape)),bp(bn(b)),C.size_t(len(b))))}
