#!/usr/bin/env python3
"""BACKEND GLOBAL INFRASTRUCTURE ECOSYSTEM PY CI entry point."""
from pathlib import Path
import subprocess
import sys

TEST = "backend/test/test_global_infrastructure_ecosystem.py"


def main():
    root = next(
        (p for p in (Path(__file__).resolve().parent, *Path(__file__).resolve().parents)
         if (p / "backend/infrastructure/manager.py").is_file()),
        None,
    )
    if root is None or not (root / TEST).is_file():
        print("Repository root or test file missing: " + TEST, file=sys.stderr)
        return 2
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", str(root / TEST), str(root / "backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_infrastructure_ecosystem/test_backend_global_infrastructure_ecosystem.py")], cwd=root
    )
    print("BACKEND GLOBAL INFRASTRUCTURE ECOSYSTEM PYTHON CI: " +
          ("PASS" if result.returncode == 0 else "FAIL"))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
