"""CDCABI candidate. Native C core; converter is an explicitly supplied oracle."""
import json, subprocess
from pathlib import Path
from . import _native
__version__="0.3.0rc2"
ALPHABET="abcdefghijklmnopqrstuvwxyz "
def _i8(values,lo=-128,hi=127):
    out=bytearray()
    for v in values:
        if type(v) is not int or not lo<=v<=hi: raise ValueError("integer range")
        out.append(v&255)
    return bytes(out)
def pack(trits): return _native.pack(_i8(trits,-1,1))
def unpack(data,n):
    if type(n) is not int or n<0: raise ValueError("length")
    return [x if x<128 else x-256 for x in _native.unpack(bytes(data),n)]
def dot(x,w): return _native.dot(_i8(x),_i8(w,-1,1))
def packed_dot(x,w): return _native.packed_dot(_i8(x),bytes(w))
def version(): return _native.version()
def base27_encode(text):
    if not isinstance(text,str): raise TypeError("text")
    out=[]
    for ch in text:
        d=ALPHABET.index(ch)
        out.extend((d//9-1,d%9//3-1,d%3-1))
    return out
def base27_decode(trits):
    t=list(trits);_i8(t,-1,1)
    if len(t)%3: raise ValueError("tryte length")
    return "".join(ALPHABET[9*(a+1)+3*(b+1)+c+1] for a,b,c in zip(t[::3],t[1::3],t[2::3]))
def encode(source,oracle):
    if not isinstance(source,str): raise TypeError("source")
    source.encode("utf-8","strict")
    r=subprocess.run(["node",str(Path(__file__).with_name("oracle.cjs")),str(Path(oracle).resolve())],input=json.dumps(source).encode("utf-8"),stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True,timeout=30)
    return json.loads(r.stdout)
def decode(ir,oracle):
    if not isinstance(ir,dict) or encode(ir.get("source"),oracle)!=ir: raise ValueError("IR mismatch")
    return ir["source"]

def crt_split(x):
    if type(x) is not int or not 0<=x<108: raise ValueError("CRT")
    return _native.crt(x)
def crt_join(a,b):
    if type(a) is not int or type(b) is not int or not 0<=a<4 or not 0<=b<27:raise ValueError("CRT")
    return _native.crt(a,b)
def matvec(x,w,rows):
    if type(rows) is not int or rows<=0:raise ValueError("rows")
    return _native.matvec(_i8(x),bytes(w),rows)
def tensor_nbytes(dtype,shape):
    if type(dtype) is not int or dtype not in (1,2,3,4):raise ValueError('dtype')
    return _native.tensor(dtype,shape)
def tensor_validate(dtype,shape,data):
    tensor_nbytes(dtype,shape);_native.tensor(dtype,shape,bytes(data));return True
def compatible(minimum,required):
    if type(minimum) is not int or type(required) is not int or not 0<=minimum<2**32 or not 0<=required<2**64:raise ValueError("version/mask")
    v=version();return minimum>>16==v["interface"]>>16 and minimum<=v["interface"] and not required&~v["capabilities"]
