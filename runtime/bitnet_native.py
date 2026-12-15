"""External pinned BitNet CLI; report failures without claiming inference."""
import argparse, hashlib, json, subprocess, time
from pathlib import Path
def sha(p):
    h=hashlib.sha256()
    with p.open('rb') as f:
        for b in iter(lambda:f.read(1<<20),b''):h.update(b)
    return h.hexdigest()
def txt(b):
    b=b or b''
    if len(b)>65536:b=b[:32768]+b'\n[truncated middle]\n'+b[-32768:]
    return b.decode('utf8',errors='replace')
def main():
    p=argparse.ArgumentParser();p.add_argument('--exe',required=True);p.add_argument('--model',required=True);p.add_argument('--prompt',required=True);p.add_argument('--tokens',type=int,default=32);p.add_argument('--threads',type=int,default=2);p.add_argument('--context',type=int,default=2048);p.add_argument('--output');a=p.parse_args()
    exe=Path(a.exe).resolve();model=Path(a.model).resolve()
    if not exe.is_file() or not model.is_file() or not 1<=a.tokens<=4096 or not 1<=a.threads<=256 or not a.tokens<a.context<=131072 or '\0' in a.prompt:raise ValueError('invalid input')
    with model.open('rb') as f:
        if f.read(4)!=b'GGUF':raise ValueError('expected GGUF')
    info={'backend':'external BitNet native CLI (Unicode baseline)','exe_sha256':sha(exe),'gguf_sha256':sha(model)}
    cmd=[str(exe),'-m',str(model),'-n',str(a.tokens),'-t',str(a.threads),'-p',a.prompt,'-ngl','0','-c',str(a.context),'--temp','0','--no-conversation','--no-display-prompt','--no-warmup']
    t=time.perf_counter()
    try:
        r=subprocess.run(cmd,cwd=exe.parent,stdin=subprocess.DEVNULL,stdout=subprocess.PIPE,stderr=subprocess.PIPE,timeout=180,check=False)
        info.update(returncode=r.returncode,stdout=txt(r.stdout),stderr=txt(r.stderr),status='success' if r.returncode==0 and txt(r.stdout).strip() else 'failed')
    except subprocess.TimeoutExpired as e:
        info.update(returncode=None,stdout=txt(e.stdout),stderr=txt(e.stderr),status='timeout')
    info['wall_ms']=(time.perf_counter()-t)*1000
    s=json.dumps(info,ensure_ascii=True,indent=2);print(json.dumps({k:v for k,v in info.items() if k not in ('stdout','stderr')}));print(info['stderr'][-4096:])
    if a.output:Path(a.output).write_text(s+'\n',encoding='utf8')
    return 0 if info['status']=='success' else 1
if __name__=='__main__':raise SystemExit(main())
