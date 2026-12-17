#!/usr/bin/env python3
"""Focused Global Foundation Ecosystem CI runner for SUPREMESETUHUB."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[6]
TESTS = [
    "backend/test/test_backend_global_foundation_ecosystem.py",
    "backend/test/test_frontend_global_foundation_ecosystem.py"
]

def main() -> int:
    missing = [path for path in TESTS if not (ROOT / path).is_file()]
    if missing:
        print("GLOBAL FOUNDATION ECOSYSTEM CI missing required tests:", *missing, sep="\n - ", file=sys.stderr)
        return 2
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *[str(ROOT / p) for p in TESTS]],
        cwd=ROOT,
        check=False,
    )
    if result.returncode:
        print("GLOBAL FOUNDATION ECOSYSTEM CI: FAIL", file=sys.stderr)
        return result.returncode
    print("GLOBAL FOUNDATION ECOSYSTEM CI: PASS")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
