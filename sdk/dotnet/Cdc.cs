using System;
using System.Runtime.InteropServices;
namespace CDCABI;
public static class Cdc {
 const string Lib="cdcabi_shared";
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern uint cdc_abi_version();
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern uint cdc_get_interface_version();
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern ulong cdc_get_capabilities();
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern int cdc_is_compatible(uint v,ulong c);
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern int cdc_b27_encode(byte ch,[Out] sbyte[] t);
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern int cdc_b27_decode(sbyte[] t,out byte ch);
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern int cdc_crt_split(byte x,out byte a,out byte b);
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern int cdc_crt_join(byte a,byte b,out byte x);
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern int cdc_trit_dot_i8(sbyte[] x,sbyte[] w,nuint n,out int result);
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern int cdc_t5_dot_i8(sbyte[] x,byte[] w,nuint len,nuint n,out int result);
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern int cdc_t5_pack(sbyte[] t,nuint n,[Out] byte[] output,nuint cap);
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern int cdc_t5_unpack(byte[] b,nuint len,[Out] sbyte[] t,nuint n);
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern int cdc_t5_matvec_i8(sbyte[] x,byte[] w,nuint len,nuint rows,nuint cols,[Out] int[] output,nuint cap);
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern int cdc_tensor_nbytes(uint dtype,ulong[] shape,uint rank,out ulong n);
 [DllImport(Lib,CallingConvention=CallingConvention.Cdecl)] static extern int cdc_tensor_validate(uint dtype,ulong[] shape,uint rank,byte[] data,nuint len);
 static void Check(int s){if(s!=0)throw new ArgumentException("CDC "+s);}
 static T[] Nonempty<T>(T[] a)=>a.Length==0?new T[1]:a;
 static int PackedSize(int n)=>n/5+(n%5==0?0:1);
 public static uint InterfaceVersion=>cdc_get_interface_version();
 public static uint LegacyVersion=>cdc_abi_version();
 public static ulong Capabilities=>cdc_get_capabilities();
 public static bool Compatible(uint v,ulong c)=>cdc_is_compatible(v,c)!=0;
 public static sbyte[] Base27Encode(string s){var r=new sbyte[checked(s.Length*3)];var tmp=new sbyte[3];for(int i=0;i<s.Length;i++){if(s[i]>127)throw new ArgumentException("symbol");Check(cdc_b27_encode((byte)s[i],tmp));Array.Copy(tmp,0,r,i*3,3);}return r;}
 public static string Base27Decode(sbyte[] t){if(t.Length%3!=0)throw new ArgumentException("shape");var chars=new char[t.Length/3];var a=new sbyte[3];for(int i=0;i<chars.Length;i++){Array.Copy(t,i*3,a,0,3);Check(cdc_b27_decode(a,out byte c));chars[i]=(char)c;}return new string(chars);}
 public static (byte,byte) CrtSplit(byte x){Check(cdc_crt_split(x,out byte a,out byte b));return(a,b);}
 public static byte CrtJoin(byte a,byte b){Check(cdc_crt_join(a,b,out byte x));return x;}
 public static int Dot(sbyte[] x,sbyte[] w){if(x.Length!=w.Length)throw new ArgumentException("shape");Check(cdc_trit_dot_i8(Nonempty(x),Nonempty(w),(nuint)x.Length,out int y));return y;}
 public static int PackedDot(sbyte[] x,byte[] w){Check(cdc_t5_dot_i8(Nonempty(x),Nonempty(w),(nuint)w.Length,(nuint)x.Length,out int y));return y;}
 public static byte[] Pack(sbyte[] t){int n=PackedSize(t.Length);var b=new byte[Math.Max(n,1)];Check(cdc_t5_pack(Nonempty(t),(nuint)t.Length,b,(nuint)n));return n==0?Array.Empty<byte>():b;}
 public static sbyte[] Unpack(byte[] b,int n){if(n<0||PackedSize(n)!=b.Length)throw new ArgumentException("shape");var t=new sbyte[Math.Max(n,1)];Check(cdc_t5_unpack(Nonempty(b),(nuint)b.Length,t,(nuint)n));return n==0?Array.Empty<sbyte>():t;}
 public static int[] Matvec(sbyte[] x,byte[] w,int rows){if(rows<=0||x.Length==0||x.Length>16777215||w.LongLength!=(long)rows*PackedSize(x.Length))throw new ArgumentException("shape");var r=new int[rows];Check(cdc_t5_matvec_i8(x,w,(nuint)w.Length,(nuint)rows,(nuint)x.Length,r,(nuint)rows));return r;}
 public static ulong TensorNbytes(uint dtype,ulong[] shape){Check(cdc_tensor_nbytes(dtype,Nonempty(shape),(uint)shape.Length,out ulong n));return n;}
 public static bool TensorValidate(uint dtype,ulong[] shape,byte[] b){Check(cdc_tensor_validate(dtype,Nonempty(shape),(uint)shape.Length,Nonempty(b),(nuint)b.Length));return true;}
}
