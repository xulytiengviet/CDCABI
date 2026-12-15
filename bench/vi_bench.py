"""Small authored Vietnamese intent benchmark; not LLM or external corpus evidence."""
import argparse, ctypes as C, hashlib, json, math, random, subprocess, time, unicodedata
from pathlib import Path
from collections import Counter
from reference.cdc import pack_t5, dot_i8

ROOT=Path(__file__).resolve().parents[1]
D=512
def features(s):
    s='^'+unicodedata.normalize('NFC',s).lower()+'$'
    out=[0]*D
    for n in (2,3,4):
        for i in range(len(s)-n+1):
            h=int.from_bytes(hashlib.blake2s(s[i:i+n].encode(),digest_size=4).digest(),'little')%D
            out[h]=min(127,out[h]+1)
    return out

def train(xs,ys,k):
    w=[[0]*D for _ in range(k)]
    rng=random.Random(42)
    ids=list(range(len(xs)))
    for _ in range(25):
        rng.shuffle(ids)
        for i in ids:
            x=xs[i];y=ys[i]
            p=max(range(k),key=lambda j:sum(a*b for a,b in zip(w[j],x)))
            if p!=y:
                for h,a in enumerate(x):
                    w[y][h]+=a;w[p][h]-=a
    return w

def quant(w):
    scale=max(sum(abs(a) for a in w)/len(w),1e-9)
    return [max(-1,min(1,int(math.copysign(math.floor(abs(a)/scale+.5),a)))) for a in w],scale

def metrics(y,p,k):
    fs=[]
    for i in range(k):
        tp=sum(a==i and b==i for a,b in zip(y,p));fp=sum(a!=i and b==i for a,b in zip(y,p));fn=sum(a==i and b!=i for a,b in zip(y,p))
        fs.append(2*tp/max(1,2*tp+fp+fn))
    return {'accuracy':sum(a==b for a,b in zip(y,p))/len(y),'macro_f1':sum(fs)/k,'correct':sum(a==b for a,b in zip(y,p))}

def native(path):
    lib=C.CDLL(str(Path(path).resolve()))
    f=lib.cdc_t5_matvec_i8
    f.argtypes=[C.POINTER(C.c_int8),C.POINTER(C.c_uint8),C.c_size_t,C.c_size_t,C.c_size_t,C.POINTER(C.c_int32),C.c_size_t]
    f.restype=C.c_int
    return f

def run_rep(name,tr,te,ytr,yte,k,fn):
    xs=list(map(features,tr));xt=list(map(features,te))
    w=train(xs,ytr,k);pairs=list(map(quant,w));tw=[a for a,s in pairs];sc=[s for a,s in pairs]
    packed=b''.join(pack_t5(a) for a in tw);raw=(C.c_uint8*len(packed)).from_buffer_copy(packed)
    def score(x):
        ref=[dot_i8(x,a) for a in tw]
        if fn:
            out=(C.c_int32*k)()
            if fn((C.c_int8*D)(*x),raw,len(packed),k,D,out,k)!=0 or list(out)!=ref: raise RuntimeError('native mismatch')
        return ref
    t=time.perf_counter()
    q=[max(range(k),key=lambda j:r[j]*sc[j]) for r in map(score,xt)]
    elapsed=time.perf_counter()-t
    p=[max(range(k),key=lambda j:sum(a*b for a,b in zip(w[j],x))) for x in xt]
    return {'representation':name,'baseline':metrics(yte,p,k),'ternary':metrics(yte,q,k),
       'parameters':k*D,'fp32_weight_bytes':k*D*4,'packed_weight_bytes':len(packed),'scale_bytes_fp32':4*k,
       'test_ms_including_python_and_native_parity':elapsed*1000,'native_exact':bool(fn),
       'input_utf8_bytes':sum(len(s.encode()) for s in te)}

def main():
    p=argparse.ArgumentParser();p.add_argument('--dataset',default=str(ROOT/'bench/vi_intents.json'));p.add_argument('--oracle');p.add_argument('--native');p.add_argument('--output');a=p.parse_args()
    blob=Path(a.dataset).read_bytes();data=json.loads(blob);tr=data['train'];te=data['test']
    norm=lambda s:unicodedata.normalize('NFC',s).casefold().strip()
    if not tr or not te or {norm(s) for _,s in tr}&{norm(s) for _,s in te}:raise ValueError('empty or split leakage')
    labs=sorted({y for y,s in tr})
    if set(y for y,s in te)!=set(labs):raise ValueError('test labels mismatch')
    ytr=[labs.index(y) for y,s in tr];yte=[labs.index(y) for y,s in te];x=[s for y,s in tr+te]
    fn=native(a.native) if a.native else None
    reps=[run_rep('Unicode',x[:len(tr)],x[len(tr):],ytr,yte,len(labs),fn)]
    if a.oracle:
        r=subprocess.run(['node',str(ROOT/'adapters/project_batch.cjs'),str(Path(a.oracle).resolve())],input=json.dumps(x).encode(),stdout=subprocess.PIPE,check=True)
        z=json.loads(r.stdout)
        # Same classifier, hashing budget and splits; projected text is not a linguistic tokenizer.
        reps.append(run_rep('CVNSS4.0',z[:len(tr)],z[len(tr):],ytr,yte,len(labs),fn))
    report={'scope':'authored intent classifier, not LLM','dataset_sha256':hashlib.sha256(blob).hexdigest(),'seed':42,'train':len(tr),'test':len(te),'labels':labs,'results':reps,'oracle_used':bool(a.oracle)}
    s=json.dumps(report,ensure_ascii=False,indent=2);print(s)
    if a.output:Path(a.output).write_text(s+'\n',encoding='utf8')
if __name__=='__main__':main()
