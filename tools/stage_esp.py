from pathlib import Path
import shutil,sys
r=Path(__file__).resolve().parents[1];d=Path(sys.argv[1]).resolve()
if d.exists():raise SystemExit("destination exists")
shutil.copytree(r/"packages/esp-idf",d)
for p in ("src/cdcabi.c","include/cdcabi.h"):
    dest=d/p;dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(r/p,dest)
