"""Validate and summarize physical measurement files. Does not authenticate hardware or approve LTS."""
import argparse,csv,hashlib,json,math,re,statistics
from pathlib import Path
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def positive(x):return math.isfinite(x) and x>0
def integrate(samples):
    if len(samples)<10:raise ValueError("need >=10 samples per phase")
    t=[a[0] for a in samples]
    if any(not math.isfinite(z) for a in samples for z in a) or any(a[1]<=0 or a[2]<0 for a in samples) or any(b<=a for a,b in zip(t,t[1:])):raise ValueError("invalid meter samples")
    joules=sum((b[0]-a[0])*(a[1]*a[2]+b[1]*b[2])/2 for a,b in zip(samples,samples[1:]))
    return t[-1]-t[0],joules
def summarize(firmware,logdir,power,metadata):
    meta=json.loads(Path(metadata).read_text())
    for k in ("board","cpu_mhz","psram_bytes","idf_version","temperature_c","meter","calibration_reference","measurement_uncertainty_j","commit"):
        if k not in meta or meta[k] is None or meta[k]=="":raise ValueError("metadata "+k)
    if not re.fullmatch(r"[0-9a-f]{40}",meta["commit"]) or not positive(float(meta["measurement_uncertainty_j"])):raise ValueError("metadata format")
    logs=sorted(Path(logdir).glob("boot-*.log"))
    if len(logs)!=10 or len({sha(p) for p in logs})!=10:raise ValueError("require ten distinct boot logs")
    groups={}
    with Path(power).open(newline="",encoding="utf-8") as fd:
        for r in csv.DictReader(fd):
            if r["phase"] not in ("active","idle"):raise ValueError("phase")
            groups.setdefault((r["boot"],r["phase"]),[]).append(tuple(float(r[k]) for k in ("time_s","voltage_v","current_a")))
    expected=sum((i*71%256-128)*(i%3-1) for i in range(512));results=[]
    for log in logs:
        data=re.findall(r"CDC_MEASURE (\{[^\r\n]+\})",log.read_text(errors="strict"))
        if len(data)!=1:raise ValueError("exactly one measurement per boot")
        r=json.loads(data[0]);elapsed=r["elapsed_us"]/1e6
        if r["n"]!=512 or r["iterations"]!=1000 or r["dot"]!=expected or not positive(elapsed) or not 0<r["min_heap"]<=min(r["heap_before"],r["heap_after"]):raise ValueError("UART measurement")
        active,aj=integrate(groups.pop((log.stem,"active"),[]));idle,ij=integrate(groups.pop((log.stem,"idle"),[]))
        if abs(active-elapsed)>max(0.001,0.1*elapsed):raise ValueError("meter and UART active durations disagree")
        net=aj-ij*active/idle
        results.append({"boot":log.stem,"serial_sha256":sha(log),"latency_us_per_dot":r["elapsed_us"]/1000,"min_heap":r["min_heap"],"active_j":aj,"idle_adjusted_j":net,"energy_resolved":net>float(meta["measurement_uncertainty_j"])})
    if groups:raise ValueError("unexpected meter boots")
    times=sorted(x["latency_us_per_dot"] for x in results)
    return {"schema":"cdc-esp-evidence/1","status":"requires-independent-review","metadata":meta,"firmware_sha256":sha(firmware),"meter_csv_sha256":sha(power),"median_us":statistics.median(times),"p95_nearest_rank_us":times[math.ceil(.95*len(times))-1],"min_heap":min(x["min_heap"] for x in results),"median_idle_adjusted_j":statistics.median(x["idle_adjusted_j"] for x in results),"all_energy_resolved":all(x["energy_resolved"] for x in results),"boots":results}
def main():
    p=argparse.ArgumentParser();p.add_argument("--firmware",required=True);p.add_argument("--logs",required=True);p.add_argument("--power",required=True);p.add_argument("--metadata",required=True);p.add_argument("--output",required=True);a=p.parse_args()
    r=summarize(a.firmware,a.logs,a.power,a.metadata)
    Path(a.output).write_text(json.dumps(r,indent=2,allow_nan=False)+"\n")
    print("measurement file consistency verified; hardware and independent signoff still required")
if __name__=="__main__":main()
