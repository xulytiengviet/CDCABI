#[link(name="cdcabi",kind="static")]
extern "C" {fn cdc_trit_dot_i8(x:*const i8,w:*const i8,n:usize,out:*mut i32)->i32;}
pub fn dot(x:&[i8],w:&[i8])->Result<i32,i32>{
 if x.len()!=w.len(){return Err(-2)}let mut y=0;
 // Empty slices have nonnull dangling pointers; C contract never dereferences at n=0.
 let s=unsafe{cdc_trit_dot_i8(x.as_ptr(),w.as_ptr(),x.len(),&mut y)};if s==0{Ok(y)}else{Err(s)}
}
#[cfg(test)]mod tests{use super::*;#[test]fn vectors(){assert_eq!(dot(&[8,2,5,1,3,7],&[1,-1,0,1,-1,1]),Ok(11));assert_eq!(dot(&[],&[]),Ok(0));assert!(dot(&[1],&[2]).is_err());assert!(dot(&[1],&[]).is_err());}}
