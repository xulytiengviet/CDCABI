"""External pinned BitNet CPU CLI: bounded execution and positive generation evidence."""
import argparse,hashlib,json,platform,re,subprocess,tempfile,time
from pathlib import Path
def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as fd:
        for b in iter(lambda:fd.read(1<<20),b""):h.update(b)
    return h.hexdigest()
def read_log(fd,limit=65536):
    fd.flush();n=fd.seek(0,2);fd.seek(0)
    if n<=limit:return fd.read().decode("utf8",errors="replace")
    first=fd.read(limit//2);fd.seek(-limit//2,2);return (first+b"\n[truncated middle]\n"+fd.read(limit//2)).decode("utf8",errors="replace")
def generated_runs(stderr):
    # Exclude prompt eval; require actual decode timings from pinned llama CLI.
    matches=re.findall(r"(?m)^.*?:\s*eval time\s*=.*?/\s*(\d+)\s*runs?\b",stderr)
    return max(map(int,matches),default=0)
def classify(code,stdout,stderr):
    n=generated_runs(stderr)
    return ("success" if code==0 and stdout.strip() and n>0 else "failed"),n
def main():
    p=argparse.ArgumentParser();p.add_argument("--exe",required=True);p.add_argument("--model",required=True);p.add_argument("--prompt",required=True);p.add_argument("--tokens",type=int,default=8);p.add_argument("--threads",type=int,default=2);p.add_argument("--context",type=int,default=256);p.add_argument("--timeout",type=int,default=600);p.add_argument("--no-mmap",action="store_true");p.add_argument("--output",required=True);a=p.parse_args()
    exe=Path(a.exe).resolve();model=Path(a.model).resolve()
    if not exe.is_file() or not model.is_file() or not 2<=a.tokens<=4096 or not 1<=a.threads<=256 or not a.tokens<a.context<=131072 or not 30<=a.timeout<=900 or "\0" in a.prompt:raise ValueError("invalid input")
    with model.open("rb") as fd:
        if fd.read(4)!=b"GGUF":raise ValueError("expected GGUF")
    info={"backend":"external BitNet native CLI (Unicode baseline)","exe_sha256":sha(exe),"gguf_sha256":sha(model),"model_bytes":model.stat().st_size,"platform":platform.platform(),"machine":platform.machine(),"threads":a.threads,"context":a.context,"requested_tokens":a.tokens,"timeout_s":a.timeout,"mmap":not a.no_mmap}
    cmd=[str(exe),"-m",str(model),"-n",str(a.tokens),"-t",str(a.threads),"-tb",str(a.threads),"-b","32","-ub","32","-p",a.prompt,"-ngl","0","-c",str(a.context),"--temp","0","--no-conversation","--no-display-prompt","--no-warmup","--log-verbosity","4"]
    if a.no_mmap:cmd.append("--no-mmap")
    t=time.perf_counter()
    with tempfile.TemporaryFile() as out,tempfile.TemporaryFile() as err:
        try:
            r=subprocess.run(cmd,cwd=exe.parent,stdin=subprocess.DEVNULL,stdout=out,stderr=err,timeout=a.timeout,check=False)
            code=r.returncode;timed=False
        except subprocess.TimeoutExpired:code=None;timed=True
        stdout,stderr=read_log(out),read_log(err)
    status,n=classify(code,stdout,stderr)
    info.update(returncode=code,status="timeout" if timed else status,decode_eval_runs=n,stdout=stdout,stderr=stderr,wall_ms=(time.perf_counter()-t)*1000)
    Path(a.output).write_text(json.dumps(info,ensure_ascii=True,indent=2)+"\n",encoding="utf8")
    print(json.dumps({k:v for k,v in info.items() if k not in ("stdout","stderr")}));print(stderr[-8192:])
    return 0 if info["status"]=="success" else 1
if __name__=="__main__":raise SystemExit(main())
