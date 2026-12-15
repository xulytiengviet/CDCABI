import json
from pathlib import Path
for p in ("README.md","THIRD_PARTY.md","SECURITY.md","governance/LTS.md","spec/ABI.md","spec/TENSOR-IR.md","spec/golden.json","docs/SDK.md","docs/INTEROP.md","packages/npm/README.md","packages/esp-idf/README.md","sdk/dotnet/README.md","sdk/README.md","services/README.md"):
    assert Path(p).is_file() and Path(p).stat().st_size>50,p
r=json.loads(Path("audit/rubric.json").read_text())
assert len(r["tracks"])==10 and r["threshold"]==90
assert all(sum(x["points"] for x in v)==100 for v in r["tracks"].values())
print("Documentation presence / rubric schema PASS (not independent review)")

m=json.loads(Path("spec/manifest.json").read_text());v=m["reference"];vs=m["version_namespaces"]
assert v==vs["npm"]==vs["nuget"]==vs["cargo"]==vs["esp_idf"]
assert json.loads(Path("packages/npm/package.json").read_text())["version"]==v
for file,version in (("setup.py",vs["python"]),("packages/python/cdcabi/__init__.py",vs["python"]),("sdk/dotnet/CDCABI.csproj",v),("examples/dotnet/Smoke.csproj",v),("sdk/rust/Cargo.toml",v),("packages/esp-idf/idf_component.yml",v),("CMakeLists.txt",vs["cmake"])):
    assert version in Path(file).read_text(),file
assert Path("docs/AUDIT-STATUS.md").is_file()
print("Version namespace synchronization PASS")

import runpy
runpy.run_path('audit/check_contract.py',run_name='__main__')
assert Path('governance/LTS-SIGNOFF.md').is_file()
