//! Safe slice-based wrappers for CDC native numerical operations.
#[link(name="cdcabi",kind="static")]
extern "C" {
 fn cdc_abi_version()->u32;
 fn cdc_get_interface_version()->u32;
 fn cdc_get_capabilities()->u64;
 fn cdc_is_compatible(v:u32,c:u64)->i32;
 fn cdc_b27_encode(ch:u8,out:*mut i8)->i32;
 fn cdc_b27_decode(t:*const i8,ch:*mut u8)->i32;
 fn cdc_crt_split(x:u8,a:*mut u8,b:*mut u8)->i32;
 fn cdc_crt_join(a:u8,b:u8,x:*mut u8)->i32;
 fn cdc_t5_size(n:usize)->usize;
 fn cdc_t5_pack(t:*const i8,n:usize,out:*mut u8,cap:usize)->i32;
 fn cdc_t5_unpack(b:*const u8,len:usize,out:*mut i8,n:usize)->i32;
 fn cdc_trit_dot_i8(x:*const i8,w:*const i8,n:usize,out:*mut i32)->i32;
 fn cdc_t5_dot_i8(x:*const i8,w:*const u8,len:usize,n:usize,out:*mut i32)->i32;
 fn cdc_t5_matvec_i8(x:*const i8,w:*const u8,len:usize,rows:usize,cols:usize,out:*mut i32,cap:usize)->i32;
 fn cdc_tensor_nbytes(dtype:u32,shape:*const u64,rank:u32,out:*mut u64)->i32;
 fn cdc_tensor_validate(dtype:u32,shape:*const u64,rank:u32,data:*const u8,len:usize)->i32;
}
pub type Result<T>=std::result::Result<T,i32>;
fn check<T>(s:i32,v:T)->Result<T>{if s==0{Ok(v)}else{Err(s)}}
fn alloc<T:Clone>(n:usize,v:T)->Result<Vec<T>>{let mut a=Vec::new();a.try_reserve_exact(n).map_err(|_|-2)?;a.resize(n,v);Ok(a)}
pub fn version()->(u32,u32,u64){unsafe{(cdc_abi_version(),cdc_get_interface_version(),cdc_get_capabilities())}}
pub fn compatible(v:u32,c:u64)->bool{unsafe{cdc_is_compatible(v,c)!=0}}
pub fn base27_encode(s:&str)->Result<Vec<i8>>{let mut r=alloc(s.len().checked_mul(3).ok_or(-3)?,0)?;for (i,ch) in s.bytes().enumerate(){let code=unsafe{cdc_b27_encode(ch,r[3*i..].as_mut_ptr())};check(code,())?;}Ok(r)}
pub fn base27_decode(t:&[i8])->Result<String>{if t.len()%3!=0{return Err(-2)}let mut r=String::new();r.try_reserve(t.len()/3).map_err(|_|-2)?;for a in t.chunks_exact(3){let mut ch=0;let s=unsafe{cdc_b27_decode(a.as_ptr(),&mut ch)};check(s,())?;r.push(ch as char);}Ok(r)}
pub fn crt_split(x:u8)->Result<(u8,u8)>{let(mut a,mut b)=(0,0);let s=unsafe{cdc_crt_split(x,&mut a,&mut b)};check(s,(a,b))}
pub fn crt_join(a:u8,b:u8)->Result<u8>{let mut x=0;let s=unsafe{cdc_crt_join(a,b,&mut x)};check(s,x)}
pub fn pack(t:&[i8])->Result<Vec<u8>>{let mut a=alloc(unsafe{cdc_t5_size(t.len())},0)?;let s=unsafe{cdc_t5_pack(t.as_ptr(),t.len(),a.as_mut_ptr(),a.len())};check(s,a)}
pub fn unpack(b:&[u8],n:usize)->Result<Vec<i8>>{if b.len()!=unsafe{cdc_t5_size(n)}{return Err(-2)}let mut a=alloc(n,0)?;let s=unsafe{cdc_t5_unpack(b.as_ptr(),b.len(),a.as_mut_ptr(),n)};check(s,a)}
pub fn dot(x:&[i8],w:&[i8])->Result<i32>{if x.len()!=w.len(){return Err(-2)}let mut y=0;let s=unsafe{cdc_trit_dot_i8(x.as_ptr(),w.as_ptr(),x.len(),&mut y)};check(s,y)}
pub fn packed_dot(x:&[i8],w:&[u8])->Result<i32>{let mut y=0;let s=unsafe{cdc_t5_dot_i8(x.as_ptr(),w.as_ptr(),w.len(),x.len(),&mut y)};check(s,y)}
pub fn matvec(x:&[i8],w:&[u8],rows:usize)->Result<Vec<i32>>{if rows==0||x.is_empty()||x.len()>16777215||rows.checked_mul(unsafe{cdc_t5_size(x.len())})!=Some(w.len()){return Err(-2)}let mut y=alloc(rows,0)?;let s=unsafe{cdc_t5_matvec_i8(x.as_ptr(),w.as_ptr(),w.len(),rows,x.len(),y.as_mut_ptr(),rows)};check(s,y)}
pub fn tensor_nbytes(dtype:u32,shape:&[u64])->Result<u64>{if !(1..=8).contains(&shape.len()){return Err(-1)}let mut n=0;let s=unsafe{cdc_tensor_nbytes(dtype,shape.as_ptr(),shape.len() as u32,&mut n)};check(s,n)}
pub fn tensor_validate(dtype:u32,shape:&[u64],b:&[u8])->Result<()>{if !(1..=8).contains(&shape.len()){return Err(-1)}check(unsafe{cdc_tensor_validate(dtype,shape.as_ptr(),shape.len() as u32,b.as_ptr(),b.len())},())}
#[cfg(test)]mod tests{use super::*;#[test]fn vectors(){assert!(compatible(256,64));assert_eq!(version().1,512);let abc="abcdefghijklmnopqrstuvwxyz ";assert_eq!(base27_decode(&base27_encode(abc).unwrap()).unwrap(),abc);for x in 0..108{let(a,b)=crt_split(x).unwrap();assert_eq!(crt_join(a,b),Ok(x));}for n in 0..256{let w:Vec<i8>=(0..n).map(|i|(i%3)as i8-1).collect();let x:Vec<i8>=(0..n).map(|i|((i*71%256)as i16-128)as i8).collect();let b=pack(&w).unwrap();let y=x.iter().zip(&w).map(|(&a,&b)|a as i32*b as i32).sum();assert_eq!(unpack(&b,n).unwrap(),w);assert_eq!(dot(&x,&w),Ok(y));assert_eq!(packed_dot(&x,&b),Ok(y));if n>0{let two=[b.as_slice(),b.as_slice()].concat();assert_eq!(matvec(&x,&two,2),Ok(vec![y,y]));assert_eq!(tensor_nbytes(4,&[2,n as u64]),Ok(two.len()as u64));assert_eq!(tensor_validate(4,&[2,n as u64],&two),Ok(()));}}assert!(unpack(&[1],1).is_err());assert!(dot(&[1],&[2]).is_err());assert!(tensor_nbytes(3,&[u64::MAX]).is_err());}}
