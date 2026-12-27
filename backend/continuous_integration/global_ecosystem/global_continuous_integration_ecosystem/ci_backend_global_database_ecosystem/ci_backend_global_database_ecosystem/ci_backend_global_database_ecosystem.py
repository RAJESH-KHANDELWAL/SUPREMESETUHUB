#!/usr/bin/env python3
"""Run BACKEND GLOBAL DATABASE ECOSYSTEM Python regression and contract tests."""
from pathlib import Path
import subprocess
import sys

TARGETS = [
    "backend/database/global_ecosystem/global_database_ecosystem/manager.py"
]
TESTS = [
    "backend/test/test_global_database_ecosystem_contracts.py",
    "backend/test/global_ecosystem/global_test_ecosystem/global_py_ecosystem/py_backend_global_database_ecosystem/test_backend_global_database_ecosystem.py"
]
ROOT = next((p for p in Path(__file__).resolve().parents if (p / "backend/__init__.py").is_file()), None)

def main() -> int:
    if ROOT is None:
        print("Repository root not found.", file=sys.stderr)
        return 2
    missing_targets = [item for item in TARGETS if not (ROOT / item).is_file()]
    missing_tests = [item for item in TESTS if not (ROOT / item).is_file()]
    if missing_targets or missing_tests:
        for item in missing_targets:
            print(f"Required BACKEND GLOBAL DATABASE ECOSYSTEM source missing: {item}", file=sys.stderr)
        for item in missing_tests:
            print(f"Required BACKEND GLOBAL DATABASE ECOSYSTEM test missing: {item}", file=sys.stderr)
        return 2
    command = [sys.executable, "-m", "pytest", "-q", *[str(ROOT / item) for item in TESTS]]
    result = subprocess.run(command, cwd=ROOT, check=False)
    print("BACKEND GLOBAL DATABASE ECOSYSTEM PYTHON CI: " + ("PASS" if result.returncode == 0 else "FAIL"))
    return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())
