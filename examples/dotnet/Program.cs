using CDCABI;
if(Cdc.InterfaceVersion!=0x200 || Cdc.Dot(new sbyte[]{8,2,5,1,3,7},new sbyte[]{1,-1,0,1,-1,1})!=11 || Cdc.Pack(new sbyte[]{1,0,-1,1,0})[0]!=196 || Cdc.Pack(Array.Empty<sbyte>()).Length!=0)throw new Exception("CDC mismatch");
try{Cdc.Dot(new sbyte[]{1},new sbyte[]{2});throw new Exception("invalid trit accepted");}catch(ArgumentException){}
Console.WriteLine("NuGet installed native Windows x64 PASS");
