#!/usr/bin/env python3
"""Domain-scoped Backend Foundation regression runner."""
from pathlib import Path
import re, subprocess, sys
def main():
    root = next((p for p in Path(__file__).resolve().parents if (p/"backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_foundation_ecosystem/test_backend_global_foundation_ecosystem.py").is_file()), None)
    if root is None: print("Repository root not found", file=sys.stderr); return 2
    name = Path(__file__).resolve().parents[1].name
    match = re.fullmatch(r"ci_backend_(?:global_)?([a-z]+)(?:_ecosystem)?", name)
    if not match: print(f"Invalid CI directory: {name}", file=sys.stderr); return 2
    domain = "operating_system" if match.group(1) == "os" else match.group(1)
    package = root/"backend/foundation/global_ecosystem/global_foundation_ecosystem"/domain/"global_ecosystem"/f"global_{domain}_ecosystem"
    if not package.is_dir(): print(f"Missing domain ecosystem: {package}", file=sys.stderr); return 2
    compile((package / "manager.py").read_bytes(), str(package / "manager.py"), "exec")
    tests=[root/"backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_foundation_ecosystem/test_backend_global_foundation_ecosystem.py",root/"backend/test/test_frontend_global_foundation_ecosystem.py"]
    missing=[str(p) for p in tests if not p.is_file()]
    if missing: print("Missing tests: "+", ".join(missing),file=sys.stderr); return 2
    result=subprocess.run([sys.executable,"-m","pytest","-q",*map(str,tests)],cwd=root)
    print(name.upper()+": "+("PASS" if result.returncode==0 else "FAIL"))
    return result.returncode
if __name__=="__main__": raise SystemExit(main())
