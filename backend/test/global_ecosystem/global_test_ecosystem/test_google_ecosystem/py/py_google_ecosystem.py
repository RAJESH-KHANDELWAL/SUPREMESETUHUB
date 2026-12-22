#!/usr/bin/env python3
"""Run the complete central Google Python test ecosystem."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[6]
TEST_ROOT = Path(__file__).resolve().parent
tests = sorted(TEST_ROOT.rglob("test_*.py"))
if not tests:
    raise SystemExit("GOOGLE PYTHON TESTS: no test files found")
command = [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *(str(path) for path in tests)]
raise SystemExit(subprocess.run(command, cwd=ROOT, check=False).returncode)
