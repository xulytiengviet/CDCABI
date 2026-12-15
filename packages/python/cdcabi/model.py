"""Bounded, versioned CDC projection container, not a general LLM model."""
import hashlib,json
from pathlib import Path
from . import pack,unpack,tensor_validate,matvec
MAX_FILE=16*1024*1024
def read_json(path):
    with Path(path).open("rb") as fd: b=fd.read(MAX_FILE+1)
    if len(b)>MAX_FILE:raise ValueError("file limit")
    return json.loads(b)
def canonical(obj):return json.dumps(obj,sort_keys=True,separators=(",",":"),ensure_ascii=True).encode()
def create(rows):
    if not isinstance(rows,list) or not rows or not isinstance(rows[0],list) or not rows[0]:raise ValueError("weights")
    n=len(rows[0]);m=len(rows)
    if m*n>1000000 or any(not isinstance(r,list) or len(r)!=n for r in rows):raise ValueError("shape")
    packed=b"".join(pack(r) for r in rows)
    return {"schema":"cdc-projection/1","dtype":4,"shape":[m,n],"weights_hex":packed.hex(),"sha256":hashlib.sha256(packed).hexdigest()}
def validate(obj):
    if not isinstance(obj,dict) or set(obj)!={"schema","dtype","shape","weights_hex","sha256"} or obj["schema"]!="cdc-projection/1" or obj["dtype"]!=4:raise ValueError("schema")
    s=obj["shape"]
    if not isinstance(s,list) or len(s)!=2 or any(type(x) is not int or x<=0 for x in s) or s[0]*s[1]>1000000:raise ValueError("shape")
    h=obj["weights_hex"]
    if not isinstance(h,str) or len(h)!=2*s[0]*((s[1]+4)//5):raise ValueError("hex size")
    b=bytes.fromhex(h)
    if b.hex()!=h or hashlib.sha256(b).hexdigest()!=obj["sha256"]:raise ValueError("integrity")
    tensor_validate(4,s,b)
    return b
def rows(obj):
    b=validate(obj);m,n=obj["shape"];stride=(n+4)//5
    return [unpack(b[i*stride:(i+1)*stride],n) for i in range(m)]
def run(obj,x):
    b=validate(obj);m,n=obj["shape"]
    if len(x)!=n:raise ValueError("shape")
    return matvec(x,b,m)
