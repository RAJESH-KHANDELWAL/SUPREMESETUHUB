#!/usr/bin/env python3
"""Canonical Backend Foundation Ecosystem Python CI runner."""
from pathlib import Path
import subprocess
import sys
TEST = "backend/test/test_backend_foundation_ecosystem/py/test_backend_foundation_ecosystem.py"
def main():
    root = next((p for p in (Path(__file__).resolve().parent, *Path(__file__).resolve().parents) if (p / "backend/foundation/manager.py").is_file()), None)
    if root is None or not (root / TEST).is_file():
        print("Backend Foundation Ecosystem CI: repository or test file missing", file=sys.stderr)
        return 2
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", str(root / TEST)], cwd=root)
    print("BACKEND FOUNDATION ECOSYSTEM PYTHON CI: " + ("PASS" if result.returncode == 0 else "FAIL"))
    return result.returncode
if __name__ == "__main__":
    raise SystemExit(main())
