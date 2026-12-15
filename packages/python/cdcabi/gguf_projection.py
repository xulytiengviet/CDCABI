"""Exact bounded GGUF v3 LE projection profile; not a llama.cpp model architecture."""
import struct
from pathlib import Path
from .model import rows,create
MAX=1000000
def string(s):
    b=s.encode("ascii");return struct.pack("<Q",len(b))+b
PREFIX=b"GGUF"+struct.pack("<IQQ",3,1,2)+string("general.architecture")+struct.pack("<I",8)+string("cdc_projection")+string("general.alignment")+struct.pack("<II",4,32)+string("cdc.weight")+struct.pack("<I",2)
def header(m,n):
    b=PREFIX+struct.pack("<QQIQ",n,m,26,0)
    return b+b"\0"*((-len(b))%32)
def export(obj,path):
    w=rows(obj);m,n=obj["shape"];data=struct.pack("<"+"i"*(m*n),*(a for row in w for a in row))
    with Path(path).open("xb") as fd:fd.write(header(m,n));fd.write(data);fd.write(b"\0"*((-len(data))%32))
def load(path):
    with Path(path).open("rb") as fd:b=fd.read(4*MAX+4096)
    if not b.startswith(PREFIX) or len(b)<len(PREFIX)+28:raise ValueError("unsupported GGUF profile")
    n,m,typ,offset=struct.unpack_from("<QQIQ",b,len(PREFIX))
    if not m or not n or m*n>MAX or typ!=26 or offset!=0:raise ValueError("GGUF shape/type")
    h=header(m,n);size=m*n*4;end=len(h)+size
    if b[:len(h)]!=h or len(b)!=end+(-size)%32 or any(b[end:]):raise ValueError("GGUF canonical bounds")
    v=struct.unpack_from("<"+"i"*(m*n),b,len(h))
    if any(x not in (-1,0,1) for x in v):raise ValueError("nonternary")
    return create([list(v[i*n:(i+1)*n]) for i in range(m)])
