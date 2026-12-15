"""Build old client once, execute identical bytes against old and new shared libraries."""
import argparse,hashlib,os,shutil,subprocess,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def run(args,**kw):subprocess.run([str(x) for x in args],check=True,**kw)
def unique(root,name):
    files=list(root.rglob(name))
    if len(files)!=1:raise RuntimeError(f"expected one {name}: {files}")
    return files[0].resolve()
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    p=argparse.ArgumentParser();p.add_argument("--arch",default="");a=p.parse_args()
    arch=["-A",a.arch] if a.arch else []
    baseline="42a593d321f7d8b571601642b759da44162a0c22"
    with tempfile.TemporaryDirectory() as d:
        d=Path(d);src=d/"previous";old=d/"old-build";new=d/"new-build";clients=d/"clients"
        run(["git","worktree","add","--detach",src,baseline],cwd=ROOT)
        try:
            for source,build in ((src,old),(ROOT,new)):
                run(["cmake","-S",source,"-B",build,*arch,"-DCMAKE_BUILD_TYPE=Release","-DBUILD_TESTING=OFF"])
                run(["cmake","--build",build,"--config","Release"])
            win=os.name=="nt";mac=__import__("sys").platform=="darwin"
            name="cdcabi_shared.dll" if win else "libcdcabi_shared.dylib" if mac else "libcdcabi_shared.so"
            oldlib=unique(old,name);newlib=unique(new,name)
            opts=[f"-DOLD_SOURCE={src}",f"-DOLD_SHARED={oldlib}"]
            if win:opts.append(f"-DOLD_IMPORT={unique(old,'cdcabi_shared.lib')}")
            run(["cmake","-S",ROOT/"audit/abi_client","-B",clients,*arch,"-DCMAKE_BUILD_TYPE=Release",*opts])
            run(["cmake","--build",clients,"--config","Release"])
            platform="windows" if win else "macos" if mac else "linux"
            if not win:run(["python3",ROOT/"audit/check_abi.py",newlib,"--platform",platform],cwd=ROOT)
            else:
                # Locate dumpbin installed with Visual Studio; any host architecture reads PE exports.
                vs=Path(os.environ.get("ProgramFiles(x86)","C:/Program Files (x86)"))/"Microsoft Visual Studio/Installer/vswhere.exe"
                install=subprocess.check_output([str(vs),"-latest","-products","*","-property","installationPath"],text=True).strip()
                candidates=sorted(Path(install).glob("VC/Tools/MSVC/*/bin/Hostx64/x64/dumpbin.exe"))
                if not candidates:candidates=sorted(Path(install).glob("VC/Tools/MSVC/*/bin/Hostarm64/arm64/dumpbin.exe"))
                if not candidates:raise RuntimeError("dumpbin not found")
                env=dict(os.environ);env["PATH"]=str(candidates[-1].parent)+os.pathsep+env["PATH"]
                run([__import__("sys").executable,ROOT/"audit/check_abi.py",newlib,"--platform",platform],cwd=ROOT,env=env)
            for test in ("test_c","test_packed","test_boundary"):
                exe=unique(clients,test+(".exe" if win else ""));digest=sha(exe)
                for lib in (oldlib,newlib):
                    env=dict(os.environ)
                    if win:shutil.copy2(lib,exe.parent/name)
                    else:env["DYLD_LIBRARY_PATH" if mac else "LD_LIBRARY_PATH"]=str(lib.parent)
                    run([exe],cwd=exe.parent,env=env)
                    if sha(exe)!=digest:raise RuntimeError("old binary modified")
                print("identical old client PASS",platform,a.arch,test,digest)
        finally:run(["git","worktree","remove","--force",src],cwd=ROOT)
if __name__=="__main__":main()
