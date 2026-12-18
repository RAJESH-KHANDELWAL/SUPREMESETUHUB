#!/usr/bin/env python3
"""Run the Adobe Core, API and Storage Python regression suites."""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
CORE_ROOT = ROOT / "backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem"
TEST_ROOT = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/py/global_ecosystem/global_py_ecosystem/py_adobe_ecosystem"
SUITES = {
    "core": [TEST_ROOT / "py_adobe_core_ecosystem/test_adobe_core_ecosystem.py"],
    "api": sorted((ROOT / "backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem").rglob("test_*.py")),
    "storage": sorted((ROOT / "backend/storage/global_ecosystem/global_storage_ecosystem/adobe_storage_ecosystem").rglob("test_*.py")),
}

def main() -> int:
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", choices=(*SUITES, "all"), nargs="?", default="all")
    args = parser.parse_args()
    selected = list(SUITES) if args.suite == "all" else [args.suite]
    tests = []
    for name in selected:
        files = SUITES[name]
        if not files or any(not path.is_file() for path in files):
            print(f"ADOBE ECOSYSTEM CI: required {name} Python test files are missing", file=sys.stderr)
            return 2
        tests.extend(files)
    command = [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *(str(path) for path in tests)]
    print("Adobe suites selected: " + ", ".join(selected), flush=True)
    result = subprocess.run(command, cwd=ROOT, check=False)
    if result.returncode:
        print(f"ADOBE ECOSYSTEM CI: FAIL ({result.returncode})", file=sys.stderr)
        return result.returncode
    print("ADOBE ECOSYSTEM CI: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
