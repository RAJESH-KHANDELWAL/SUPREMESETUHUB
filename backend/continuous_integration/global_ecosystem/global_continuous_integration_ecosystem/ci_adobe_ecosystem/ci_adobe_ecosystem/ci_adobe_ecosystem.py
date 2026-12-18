#!/usr/bin/env python3
"""Run the implemented Adobe Core Python regression suite."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
CORE_TEST = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/py/global_ecosystem/global_py_ecosystem/py_adobe_ecosystem/py_adobe_core_ecosystem/test_adobe_core_ecosystem.py"

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", choices=("core", "all"), nargs="?", default="all")
    args = parser.parse_args()
    if not CORE_TEST.is_file():
        print(f"ADOBE CORE CI: required Python test file missing: {CORE_TEST}", file=sys.stderr)
        return 2
    command = [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", str(CORE_TEST)]
    print("Adobe Core Python suite selected", flush=True)
    result = subprocess.run(command, cwd=ROOT, check=False)
    if result.returncode:
        print(f"ADOBE CORE PYTHON CI: FAIL ({result.returncode})", file=sys.stderr)
        return result.returncode
    print("ADOBE CORE PYTHON CI: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
