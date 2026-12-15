using System;
using System.Runtime.InteropServices;
namespace CDCABI;
public static class Cdc {
 [DllImport("cdcabi_shared",CallingConvention=CallingConvention.Cdecl)] static extern uint cdc_get_interface_version();
 [DllImport("cdcabi_shared",CallingConvention=CallingConvention.Cdecl)] static extern int cdc_trit_dot_i8(sbyte[] x,sbyte[] w,nuint n,out int result);
 [DllImport("cdcabi_shared",CallingConvention=CallingConvention.Cdecl)] static extern int cdc_t5_pack(sbyte[] t,nuint n,[Out] byte[] output,nuint cap);
 public static uint InterfaceVersion => cdc_get_interface_version();
 public static int Dot(sbyte[] x,sbyte[] w){
  ArgumentNullException.ThrowIfNull(x);ArgumentNullException.ThrowIfNull(w);
  if(x.Length!=w.Length)throw new ArgumentException("shape");
  int n=x.Length;if(n==0){x=new sbyte[1];w=new sbyte[1];}
  int status=cdc_trit_dot_i8(x,w,(nuint)n,out int y);if(status!=0)throw new ArgumentException("CDC "+status);return y;
 }
 public static byte[] Pack(sbyte[] t){
  ArgumentNullException.ThrowIfNull(t);int n=t.Length;if(n==0)t=new sbyte[1];
  int len=n/5+(n%5==0?0:1);byte[] b=new byte[Math.Max(len,1)];
  if(cdc_t5_pack(t,(nuint)n,b,(nuint)len)!=0)throw new ArgumentException("trit");
  if(len==0)return Array.Empty<byte>();return b;
 }
}
