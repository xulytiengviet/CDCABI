package cdcabi
import "testing"
func TestDot(t *testing.T){y,e:=Dot([]int8{8,2,5,1,3,7},[]int8{1,-1,0,1,-1,1});if e!=nil||y!=11{t.Fatal(y,e)};if y,e=Dot(nil,nil);e!=nil||y!=0{t.Fatal(y,e)};if _,e=Dot([]int8{1},[]int8{2});e==nil{t.Fatal("invalid")}}
