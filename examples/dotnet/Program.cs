using CDCABI;
using System.Linq;
if(Cdc.InterfaceVersion!=512 || !Cdc.Compatible(256,64))throw new Exception("version");
string alphabet="abcdefghijklmnopqrstuvwxyz ";
if(Cdc.Base27Decode(Cdc.Base27Encode(alphabet))!=alphabet)throw new Exception("alphabet");
for(int i=0;i<108;i++){var(a,b)=Cdc.CrtSplit((byte)i);if(Cdc.CrtJoin(a,b)!=i)throw new Exception("CRT");}
for(int n=0;n<256;n++){var x=Enumerable.Range(0,n).Select(i=>(sbyte)(i*71%256-128)).ToArray();var w=Enumerable.Range(0,n).Select(i=>(sbyte)(i%3-1)).ToArray();int y=x.Zip(w,(a,b)=>(int)a*b).Sum();var p=Cdc.Pack(w);if(!Cdc.Unpack(p,n).SequenceEqual(w)||Cdc.Dot(x,w)!=y||Cdc.PackedDot(x,p)!=y)throw new Exception("parity");if(n>0){var two=p.Concat(p).ToArray();if(!Cdc.Matvec(x,two,2).SequenceEqual(new[]{y,y})||Cdc.TensorNbytes(4,new ulong[]{2,(ulong)n})!=(ulong)two.Length||!Cdc.TensorValidate(4,new ulong[]{2,(ulong)n},two))throw new Exception("tensor");}}
try{Cdc.Unpack(new byte[]{1},1);throw new Exception("padding accepted");}catch(ArgumentException){}
Console.WriteLine("NuGet installed native numerical surface PASS");
