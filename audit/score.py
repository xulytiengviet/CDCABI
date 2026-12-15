"""Fail-closed release gate. CI supplies needs JSON; no self-assigned passing scores."""
import argparse,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def score(rubric,needs):
    if rubric.get("threshold")!=90:raise ValueError("threshold")
    tracks={}
    for name,criteria in rubric["tracks"].items():
        if sum(x["points"] for x in criteria)!=100 or len({x["evidence"] for x in criteria})!=len(criteria) or any(type(x["points"]) is not int or x["points"]<=0 for x in criteria):raise ValueError("rubric")
        rows=[]
        for c in criteria:
            e=needs.get(c["evidence"],{})
            result=e.get("result","missing") if isinstance(e,dict) else "invalid"
            rows.append(dict(c,result=result,earned=c["points"] if result=="success" else 0))
        points=sum(x["earned"] for x in rows);blocked=[x["evidence"] for x in rows if x["mandatory"] and x["result"]!="success"]
        tracks[name]={"score":points,"pass":points>=90 and not blocked,"blocked":blocked,"criteria":rows}
    global_blocked=[k for k in rubric.get("global_mandatory",[]) if needs.get(k,{}).get("result")!="success"]
    return {"schema":"cdc-audit-report/1","threshold":90,"pass":bool(tracks) and not global_blocked and all(x["pass"] for x in tracks.values()),"global_blocked":global_blocked,"tracks":tracks}
def main():
    p=argparse.ArgumentParser();p.add_argument("--needs",required=True);p.add_argument("--output",required=True);a=p.parse_args()
    r=score(json.loads((ROOT/"audit/rubric.json").read_text()),json.loads(Path(a.needs).read_text()))
    Path(a.output).write_text(json.dumps(r,indent=2)+"\n")
    for name,x in r["tracks"].items():print(f"{name}: {x['score']}/100 {'PASS' if x['pass'] else 'BLOCKED'} missing/failed={','.join(x['blocked'])}")
    print("Global blocked:",",".join(r["global_blocked"]))
    return 0 if r["pass"] else 1
if __name__=="__main__":sys.exit(main())
