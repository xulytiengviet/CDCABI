import argparse,json,time,random,statistics,sys
from pathlib import Path
from . import version,pack,unpack,dot,packed_dot,encode,decode,base27_encode,base27_decode
from .model import read_json,create,validate,rows,run
from . import gguf_projection
def read_model(path):return gguf_projection.load(path) if Path(path).suffix.lower()=='.gguf' else read_json(path)
def nums(s):return [] if not s else [int(v) for v in s.split(",")]
def bench(n,reps):
    if not 1<=n<=65536 or not 1<=reps<=1000 or n*reps>5000000:raise ValueError("benchmark budget")
    rng=random.Random(42);x=[rng.randrange(-128,128) for _ in range(n)];w=[rng.randrange(-1,2) for _ in x];b=pack(w);expected=sum(a*c for a,c in zip(x,w));times=[]
    for _ in range(reps):
        t=time.perf_counter_ns();y=packed_dot(x,b);times.append(time.perf_counter_ns()-t)
        if y!=expected:raise RuntimeError("parity")
    return {"scope":"Python wrapper + native packed dot","seed":42,"n":n,"repetitions":reps,"median_ns":statistics.median(times),"max_ns":max(times),"expected":expected,"packed_bytes":len(b)}
def audit():
    checks={"base27":base27_decode(base27_encode("abcdefghijklmnopqrstuvwxyz "))=="abcdefghijklmnopqrstuvwxyz ","t5":pack([1,0,-1,1,0])==bytes([196]),"dot":dot([2,-3],[1,-1])==5,"model":run(create([[1,-1]]),[2,-3])==[5]}
    return {"scope":"local numerical self-test; not LTS audit","checks":checks,"pass":all(checks.values()),"version":version()}
def main():
    p=argparse.ArgumentParser(prog="cdc");s=p.add_subparsers(dest="command",required=True)
    for name in ("doctor","version","audit"):s.add_parser(name)
    q=s.add_parser("pack");q.add_argument("trits")
    q=s.add_parser("unpack");q.add_argument("hex");q.add_argument("n",type=int)
    q=s.add_parser("dot");q.add_argument("x");q.add_argument("w")
    for name in ("encode","decode"):
        q=s.add_parser(name);q.add_argument("--oracle",required=True);q.add_argument("text")
    q=s.add_parser("bench");q.add_argument("--n",type=int,default=512);q.add_argument("--reps",type=int,default=25)
    for name in ("inspect","validate","run"):
        q=s.add_parser(name);q.add_argument("model")
        if name=="run":q.add_argument("x")
    q=s.add_parser("convert");q.add_argument("source");q.add_argument("output");q.add_argument("--to",choices=("cdc","json","gguf"),required=True)
    a=p.parse_args()
    try:
        if a.command in ("doctor","version"):r=version()
        elif a.command=="pack":r=pack(nums(a.trits)).hex()
        elif a.command=="unpack":r=unpack(bytes.fromhex(a.hex),a.n)
        elif a.command=="dot":r=dot(nums(a.x),nums(a.w))
        elif a.command=="encode":r=encode(a.text,a.oracle)
        elif a.command=="decode":r=decode(json.loads(a.text),a.oracle)
        elif a.command=="bench":r=bench(a.n,a.reps)
        elif a.command=="audit":r=audit()
        elif a.command=="convert":
            obj=read_model(a.source);model=create(obj) if isinstance(obj,list) else obj
            validate(model)
            if a.to=="gguf":gguf_projection.export(model,a.output)
            else:
                result=model if a.to=="cdc" else rows(model)
                with Path(a.output).open("x",encoding="utf-8") as fd:json.dump(result,fd)
            r={"output":a.output,"scope":"CDC projection only"}
        else:
            obj=read_model(a.model);b=validate(obj)
            r=run(obj,nums(a.x)) if a.command=="run" else {"valid":True,"schema":obj["schema"],"shape":obj["shape"],"packed_bytes":len(b),"sha256":obj["sha256"]}
        print(json.dumps(r,ensure_ascii=True))
        if a.command=="audit" and not r["pass"]:return 1
        return 0
    except (ValueError,TypeError,OSError,RuntimeError,OverflowError) as e:p.exit(2,str(e)+"\n")
if __name__=="__main__":raise SystemExit(main())
