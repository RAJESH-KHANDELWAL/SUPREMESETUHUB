#!/usr/bin/env python3
"""Repository-level Adobe ecosystem test entry point; delegates to Backend."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[5]
RUNNER = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py/py_adobe_ecosystem.py"
if not RUNNER.is_file():
    print(f"Missing Backend Adobe Python test runner: {RUNNER}", file=sys.stderr)
    raise SystemExit(2)
raise SystemExit(subprocess.run([sys.executable, str(RUNNER), *sys.argv[1:]], cwd=ROOT, check=False).returncode)
