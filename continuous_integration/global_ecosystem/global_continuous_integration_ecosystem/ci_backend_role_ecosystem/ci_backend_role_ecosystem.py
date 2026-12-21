"""CI entry point for backend role."""
from pathlib import Path
import subprocess, sys

def root():
    for p in Path(__file__).resolve().parents:
        if (p / "backend" / "role" / "global_ecosystem" / "global_role_ecosystem").is_dir(): return p
    raise RuntimeError("Repository root/backend role module not found")

def main():
    m=root()/"backend"/"role"/"global_ecosystem"/"global_role_ecosystem"
    required=[m/"README.md",m/"__init__.py",m/"manager.py"]
    missing=[str(x) for x in required if not x.is_file()]
    if missing: print("\n".join(missing),file=sys.stderr); return 1
    r=subprocess.run([sys.executable,"-m","py_compile",str(m/"manager.py")],check=False)
    if r.returncode: return r.returncode
    print("Backend role CI passed"); return 0

if __name__=="__main__": raise SystemExit(main())
