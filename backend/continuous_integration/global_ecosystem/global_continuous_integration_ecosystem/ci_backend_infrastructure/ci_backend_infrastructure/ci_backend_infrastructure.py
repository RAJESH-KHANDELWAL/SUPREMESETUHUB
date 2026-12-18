#!/usr/bin/env python3
"""Backend Infrastructure CI: root manager and frontend contract regressions."""
from pathlib import Path
import subprocess, sys
def find_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "backend/test/test_backend_infrastructure_managers.py").is_file(): return parent
    raise RuntimeError("Repository root not found")
def main():
    root = find_root()
    tests = ["backend/test/test_backend_infrastructure_managers.py", "backend/test/test_frontend_infrastructure_scaffold.py"]
    missing = [p for p in tests if not (root / p).is_file()]
    if missing:
        print("Missing Infrastructure tests: " + ", ".join(missing), file=sys.stderr); return 2
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *[str(root / p) for p in tests]], cwd=root)
    print("BACKEND INFRASTRUCTURE CI: " + ("PASS" if result.returncode == 0 else "FAIL"))
    return result.returncode
if __name__ == "__main__": raise SystemExit(main())
