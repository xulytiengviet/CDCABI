"""Shared bounded operations for local REST and MCP."""
import cdcabi as c
from cdcabi.model import validate,run
MAX=4096
def vec(v):
    if not isinstance(v,list) or len(v)>MAX or any(type(a) is not int for a in v):raise ValueError("vector")
    return v
def dispatch(op,p):
    if not isinstance(p,dict):raise ValueError("object")
    if op=="version":return c.version()
    if op=="dot":return c.dot(vec(p["x"]),vec(p["w"]))
    if op=="packed-dot":return c.packed_dot(vec(p["x"]),bytes(vec(p["w"])))
    if op=="pack":return list(c.pack(vec(p["trits"])))
    if op=="unpack":
        n=p["n"]
        if type(n) is not int or not 0<=n<=MAX:raise ValueError("length")
        return c.unpack(bytes(vec(p["bytes"])),n)
    if op=="base27-encode":
        s=p["text"]
        if not isinstance(s,str) or len(s)>MAX:raise ValueError("text")
        return c.base27_encode(s)
    if op=="base27-decode":return c.base27_decode(vec(p["trits"]))
    if op=="crt-split":return c.crt_split(p["x"])
    if op=="crt-join":return c.crt_join(p["a"],p["b"])
    if op=="tensor-size":return c.tensor_nbytes(p["dtype"],vec(p["shape"]))
    if op=="validate":return {"valid":True,"bytes":len(validate(p["model"]))}
    if op=="run":return run(p["model"],vec(p["x"]))
    raise KeyError("operation")
OPS=("version","dot","packed-dot","pack","unpack","base27-encode","base27-decode","crt-split","crt-join","tensor-size","validate","run")
