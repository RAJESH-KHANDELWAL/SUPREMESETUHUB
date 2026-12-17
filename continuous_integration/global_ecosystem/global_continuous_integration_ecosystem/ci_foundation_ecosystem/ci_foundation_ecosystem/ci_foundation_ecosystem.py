#!/usr/bin/env python3
"""Focused Foundation CI runner for SUPREMESETUHUB."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[4]
TESTS = [
    "backend/test/test_backend_foundation.py"
]

def main() -> int:
    missing = [path for path in TESTS if not (ROOT / path).is_file()]
    if missing:
        print("FOUNDATION CI missing required tests:", *missing, sep="\n - ", file=sys.stderr)
        return 2
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *[str(ROOT / p) for p in TESTS]],
        cwd=ROOT,
        check=False,
    )
    if result.returncode:
        print("FOUNDATION CI: FAIL", file=sys.stderr)
        return result.returncode
    print("FOUNDATION CI: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
