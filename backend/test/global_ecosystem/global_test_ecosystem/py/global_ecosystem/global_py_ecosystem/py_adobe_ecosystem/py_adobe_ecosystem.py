#!/usr/bin/env python3
"""Discover and run the implemented Adobe ecosystem Python test suites."""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[7]
HERE = Path(__file__).resolve().parent
SUITES = sorted(path for path in HERE.glob("py_adobe_*_ecosystem") if path.is_dir())
TESTS = sorted(file for suite in SUITES for file in suite.rglob("test_*.py"))
if not TESTS:
    print("ADOBE PYTHON TESTS: no test files found", file=sys.stderr)
    raise SystemExit(2)
command = [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *(str(path) for path in TESTS)]
print("Adobe Python suites: " + ", ".join(path.name for path in SUITES), flush=True)
raise SystemExit(subprocess.run(command, cwd=ROOT, check=False).returncode)
