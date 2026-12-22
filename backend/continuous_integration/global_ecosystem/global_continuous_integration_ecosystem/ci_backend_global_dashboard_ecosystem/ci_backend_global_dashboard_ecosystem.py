#!/usr/bin/env python3
"""Run the Global Dashboard Ecosystem Python regression suite."""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[5]
TEST = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/test_dashboard_ecosystem/py/test_global_dashboard_ecosystem.py"

def main() -> int:
    if not TEST.is_file():
        print(f"Required Global Dashboard Ecosystem test is missing: {TEST}", file=sys.stderr)
        return 2
    return subprocess.run([sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", str(TEST)], cwd=ROOT, check=False).returncode

if __name__ == "__main__":
    raise SystemExit(main())
