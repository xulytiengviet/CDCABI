import argparse,json,re,subprocess
from pathlib import Path
def main():
 p=argparse.ArgumentParser();p.add_argument("library");p.add_argument("--platform",choices=["linux","macos","windows"],required=True);a=p.parse_args()
 expected=set(json.loads(Path("spec/abi-symbols.json").read_text())["symbols"])
 header=Path("include/cdcabi.h").read_text()
 declared=set(re.findall(r"^(?:uint32_t|uint64_t|int|size_t|const char \*)\s*CDC_CALL\s+(cdc_\w+)\(",header,re.M))
 if declared!=expected:raise SystemExit(f"header mismatch: {declared^expected}")
 cmd={"linux":["nm","-D","--defined-only",a.library],"macos":["nm","-gU",a.library],"windows":["dumpbin","/exports",a.library]}[a.platform]
 out=subprocess.check_output(cmd,text=True,errors="replace")
 exported=set(re.findall(r"\b_?(cdc_\w+)\b",out))
 if exported!=expected:raise SystemExit(f"export mismatch: {exported^expected}")
 print("ABI public symbols PASS",len(expected),a.platform)
if __name__=="__main__":main()
