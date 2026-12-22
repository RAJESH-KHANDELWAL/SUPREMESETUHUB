#!/usr/bin/env python3
"""Run the Dashboard Ecosystem Python regression suite."""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
TESTS = (
    ROOT / "backend/test/global_ecosystem/global_test_ecosystem/test_dashboard_ecosystem/py/test_dashboard_ecosystem.py",
    ROOT / "backend/test/global_ecosystem/global_test_ecosystem/test_dashboard_ecosystem/py/test_global_dashboard_ecosystem.py",
)

def main() -> int:
    missing = [test for test in TESTS if not test.is_file()]
    if missing:
        for test in missing:
            print(f"Required Dashboard Ecosystem test is missing: {test}", file=sys.stderr)
        return 2
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *(str(test) for test in TESTS)],
        cwd=ROOT,
        check=False,
    ).returncode

if __name__ == "__main__":
    raise SystemExit(main())
