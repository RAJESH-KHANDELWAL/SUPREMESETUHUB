#!/usr/bin/env python3
"""Run Backend Foundation regression tests."""
from pathlib import Path
import subprocess, sys
def root():
    for p in Path(__file__).resolve().parents:
        if (p / "backend/test/test_backend_foundation.py").is_file(): return p
    raise RuntimeError("Repository root not found")
def main():
    r=root(); tests=[r/"backend/test/test_backend_foundation.py"]
    missing=[str(x) for x in tests if not x.is_file()]
    if missing: print("Missing tests: "+", ".join(missing),file=sys.stderr); return 2
    result=subprocess.run([sys.executable,"-m","pytest","-q",*map(str,tests)],cwd=r)
    print("BACKEND FOUNDATION CI: "+("PASS" if result.returncode==0 else "FAIL"))
    return result.returncode
if __name__=="__main__": raise SystemExit(main())
