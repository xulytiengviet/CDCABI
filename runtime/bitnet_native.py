"""External native llama-cli adapter; no conversion of CDC weights to GGUF."""
import argparse, hashlib, json, subprocess, time
from pathlib import Path
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def main():
    p=argparse.ArgumentParser();p.add_argument('--exe',required=True);p.add_argument('--model',required=True);p.add_argument('--prompt',required=True);p.add_argument('--tokens',type=int,default=32);p.add_argument('--threads',type=int,default=2);p.add_argument('--context',type=int,default=2048);p.add_argument('--output');a=p.parse_args()
    exe=Path(a.exe).resolve();model=Path(a.model).resolve()
    if not exe.is_file() or not model.is_file() or not 1<=a.tokens<=4096 or not 1<=a.threads<=256 or not a.tokens<a.context<=131072 or '\0' in a.prompt:raise ValueError('invalid input')
    with model.open('rb') as f:
        if f.read(4)!=b'GGUF':raise ValueError('expected GGUF')
    model_hash=sha(model);exe_hash=sha(exe)
    t=time.perf_counter()
    r=subprocess.run([str(exe),'-m',str(model),'-n',str(a.tokens),'-t',str(a.threads),'-p',a.prompt,'-ngl','0','-c',str(a.context),'--temp','0','--no-conversation','--no-display-prompt','--no-warmup'],cwd=exe.parent,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=180,check=True)
    out={'backend':'external BitNet native CLI (Unicode baseline)','exe_sha256':exe_hash,'gguf_sha256':model_hash,'wall_ms':(time.perf_counter()-t)*1000,'stdout':r.stdout.decode('utf8',errors='replace'),'stderr':r.stderr.decode('utf8',errors='replace')}
    s=json.dumps(out,ensure_ascii=False,indent=2);print(s)
    if a.output:Path(a.output).write_text(s+'\n',encoding='utf8')
if __name__=='__main__':main()
