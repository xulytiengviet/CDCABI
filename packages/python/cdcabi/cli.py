import argparse,json
from . import version,pack,unpack,dot,encode,decode
def nums(s): return [] if not s else [int(v) for v in s.split(",")]
def main():
    p=argparse.ArgumentParser(prog="cdc");s=p.add_subparsers(dest="command",required=True)
    s.add_parser("doctor");s.add_parser("version")
    q=s.add_parser("pack");q.add_argument("trits")
    q=s.add_parser("unpack");q.add_argument("hex");q.add_argument("n",type=int)
    q=s.add_parser("dot");q.add_argument("x");q.add_argument("w")
    for name in ("encode","decode"):
        q=s.add_parser(name);q.add_argument("--oracle",required=True);q.add_argument("text")
    a=p.parse_args()
    try:
        if a.command in ("doctor","version"):r=version()
        elif a.command=="pack":r=pack(nums(a.trits)).hex()
        elif a.command=="unpack":r=unpack(bytes.fromhex(a.hex),a.n)
        elif a.command=="dot":r=dot(nums(a.x),nums(a.w))
        elif a.command=="encode":r=encode(a.text,a.oracle)
        else:r=decode(json.loads(a.text),a.oracle)
        print(json.dumps(r,ensure_ascii=True))
    except (ValueError,TypeError,OSError,RuntimeError) as e:p.exit(2,str(e)+"\n")
if __name__=="__main__": main()
