"""Detect changes to the entire candidate public header, including macros and signatures."""
import json,re
from pathlib import Path
def canonical(s):
    s=re.sub(r"/\*[\s\S]*?\*/","",s)
    s=re.sub(r"//[^\n]*","",s)
    return [re.sub(r"\s+","",x.strip()) for x in s.splitlines() if x.strip()]
def main():
    c=json.loads(Path("spec/abi-contract.json").read_text())
    h=canonical(Path("include/cdcabi.h").read_text())
    if h!=c["header_tokens"]:raise SystemExit("ABI contract drift: require RFC and review, do not regenerate silently")
    print("ABI contract signature/constant snapshot PASS (candidate only)")
if __name__=="__main__":main()
