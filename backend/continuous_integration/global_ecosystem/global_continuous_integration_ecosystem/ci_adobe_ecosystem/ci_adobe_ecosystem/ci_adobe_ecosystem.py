#!/usr/bin/env python3
"""Run the implemented Adobe Ecosystem Python regression suites."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
TEST_ROOT = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py"
PYTHON_RUNNER = TEST_ROOT / "py_adobe_ecosystem.py"
CORE_TEST = TEST_ROOT / "py_adobe_core_ecosystem/test_adobe_core_ecosystem.py"

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("suite", choices=("core", "all"), nargs="?", default="all")
    args = parser.parse_args()
    if args.suite == "core":
        if not CORE_TEST.is_file():
            print(f"ADOBE CORE CI: required test file missing: {CORE_TEST}", file=sys.stderr)
            return 2
        command = [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", str(CORE_TEST)]
    else:
        if not PYTHON_RUNNER.is_file():
            print(f"ADOBE ECOSYSTEM CI: Python test runner missing: {PYTHON_RUNNER}", file=sys.stderr)
            return 2
        command = [sys.executable, str(PYTHON_RUNNER)]
    print(f"Adobe {args.suite} Python test suite selected", flush=True)
    result = subprocess.run(command, cwd=ROOT, check=False)
    if result.returncode:
        print(f"ADOBE ECOSYSTEM PYTHON CI: FAIL ({result.returncode})", file=sys.stderr)
        return result.returncode
    print("ADOBE ECOSYSTEM PYTHON CI: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
