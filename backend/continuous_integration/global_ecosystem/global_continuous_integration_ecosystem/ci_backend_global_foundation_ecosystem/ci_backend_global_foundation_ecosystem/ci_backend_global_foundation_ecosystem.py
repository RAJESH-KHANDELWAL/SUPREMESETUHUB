#!/usr/bin/env python3
"""Run Backend Global Foundation Python regression tests."""
from pathlib import Path
import subprocess, sys
TEST = "backend/test/global_ecosystem/global_test_ecosystem/py/global_ecosystem/global_py_ecosystem/py_backend_global_foundation_ecosystem/test_backend_global_foundation_ecosystem.py"
def main():
    root = next((p for p in (Path(__file__).resolve().parent, *Path(__file__).resolve().parents) if (p / "backend/foundation/manager.py").is_file()), None)
    if root is None or not (root / TEST).is_file():
        print("Backend Global Foundation CI: repository or nested test file missing", file=sys.stderr); return 2
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", str(root / TEST)], cwd=root)
    print("BACKEND GLOBAL FOUNDATION PYTHON CI: " + ("PASS" if result.returncode == 0 else "FAIL"))
    return result.returncode
if __name__ == "__main__": raise SystemExit(main())
