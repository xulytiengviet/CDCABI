"""Independent-source POS lexicon baseline and Vcorplus representation benchmark. No LLM claims."""
import argparse,collections,gzip,hashlib,json,subprocess,unicodedata,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def ud(p):
    a=[]
    for line in Path(p).read_text(encoding="utf-8").splitlines():
        if not line or line.startswith("#"):continue
        c=line.split("\t")
        if len(c)==10 and c[0].isdigit() and c[3]!="_":a.append((c[1],c[3]))
    if not a:raise ValueError("empty UD")
    return a
def project(a,oracle):
    out=[]
    for i in range(0,len(a),2000):
        p=subprocess.run(["node",str(ROOT/"adapters/project_batch.cjs"),str(oracle)],input=json.dumps(a[i:i+2000]).encode(),capture_output=True,check=True,timeout=120)
        out.extend(json.loads(p.stdout))
    return out
def pos(tr,te,labels,rep):
    cnt=collections.defaultdict(collections.Counter);allc=collections.Counter(y for _,y in tr)
    for (s,y),x in zip(tr,rep[:len(tr)]):cnt[x][y]+=1
    pred=[cnt[x].most_common(1)[0][0] if x in cnt else allc.most_common(1)[0][0] for x in rep[len(tr):]]
    y=[v for _,v in te];f=[]
    for l in labels:
        tp=sum(a==b==l for a,b in zip(y,pred));fp=sum(a!=l and b==l for a,b in zip(y,pred));fn=sum(a==l and b!=l for a,b in zip(y,pred));f.append(2*tp/max(1,2*tp+fp+fn))
    return {"accuracy":sum(a==b for a,b in zip(y,pred))/len(y),"macro_f1":sum(f)/len(f),"vocabulary":len(cnt),"oov":sum(x not in cnt for x in rep[len(tr):]),"test_utf8_bytes":sum(len(x.encode()) for x in rep[len(tr):])}
def main():
    p=argparse.ArgumentParser();p.add_argument("--train",required=True);p.add_argument("--test",required=True);p.add_argument("--oracle",required=True);p.add_argument("--vcor");p.add_argument("--vcor-sha");p.add_argument("--output",required=True);a=p.parse_args()
    tr,te=ud(a.train),ud(a.test);labels=sorted({y for _,y in tr+te})
    norm=lambda s:unicodedata.normalize("NFC",s).casefold()
    x=[norm(s) for s,_ in tr+te];u=list(dict.fromkeys(x));z=project(u,a.oracle);d=dict(zip(u,z));cv=[d[s] for s in x]
    out={"scope":"UD-VTB UPOS lexicon baseline, not contextual tagging or LLM","train_tokens":len(tr),"test_tokens":len(te),"train_sha256":sha(a.train),"test_sha256":sha(a.test),"oracle_sha256":sha(a.oracle),"unicode":pos(tr,te,labels,x),"cvnss":pos(tr,te,labels,cv)}
    if a.vcor:
        if not a.vcor_sha or sha(a.vcor)!=a.vcor_sha:raise ValueError("Vcorplus shard hash")
        texts=[]
        with gzip.open(a.vcor,"rt",encoding="utf-8") as fd:
            for line in fd:
                r=json.loads(line);s=r.get("text")
                if isinstance(s,str) and s and len(s.encode())<=65536:texts.append(s)
                if len(texts)==1000:break
        if len(texts)!=1000:raise ValueError("Vcorplus sample missing")
        t=time.perf_counter();z=project(texts,a.oracle);elapsed=time.perf_counter()-t
        out["vcorplus"]={"scope":"first 1000 eligible records from pinned test shard; not entire corpus","rows":len(texts),"sha256":a.vcor_sha,"unicode_bytes":sum(len(x.encode()) for x in texts),"cvss_bytes":sum(len(x.encode()) for x in z),"elapsed_s":elapsed,"source_retained_by_oracle_adapter":True}
    s=json.dumps(out,indent=2);print(s);Path(a.output).write_text(s+"\n")
if __name__=="__main__":main()
