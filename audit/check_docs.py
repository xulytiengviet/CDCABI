import json
from pathlib import Path
for p in ("README.md","THIRD_PARTY.md","SECURITY.md","governance/LTS.md","spec/ABI.md","spec/TENSOR-IR.md","spec/golden.json","docs/SDK.md","docs/INTEROP.md","packages/npm/README.md","packages/esp-idf/README.md","sdk/dotnet/README.md","sdk/README.md","services/README.md"):
    assert Path(p).is_file() and Path(p).stat().st_size>50,p
r=json.loads(Path("audit/rubric.json").read_text())
assert len(r["tracks"])==10 and r["threshold"]==90
assert all(sum(x["points"] for x in v)==100 for v in r["tracks"].values())
print("Documentation presence / rubric schema PASS (not independent review)")
