#!/usr/bin/env python3
"""Run Backend Foundation Ecosystem Python regression tests."""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
TEST = ROOT / "backend/test/test_backend_foundation_ecosystem/py/test_backend_foundation_ecosystem.py"

def main() -> int:
    if not TEST.is_file():
        print(f"BACKEND FOUNDATION ECOSYSTEM CI: required test file missing: {TEST}", file=sys.stderr)
        return 2
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", str(TEST)],
        cwd=ROOT,
        check=False,
    )
    if result.returncode:
        print(f"BACKEND FOUNDATION ECOSYSTEM PYTHON CI: FAIL ({result.returncode})", file=sys.stderr)
        return result.returncode
    print("BACKEND FOUNDATION ECOSYSTEM PYTHON CI: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
