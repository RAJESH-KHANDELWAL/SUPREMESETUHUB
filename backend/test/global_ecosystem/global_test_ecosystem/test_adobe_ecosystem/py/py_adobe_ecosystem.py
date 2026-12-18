#!/usr/bin/env python3
"""Run every implemented Adobe Ecosystem Python test in this directory."""
from pathlib import Path
import subprocess
import sys

TEST_ROOT = Path(__file__).resolve().parent
REPOSITORY_ROOT = TEST_ROOT.parents[5]
test_files = sorted(TEST_ROOT.rglob("test_*.py"))
if not test_files:
    print("ADOBE ECOSYSTEM PYTHON TESTS: no test files found.", file=sys.stderr)
    raise SystemExit(2)

command = [
    sys.executable, "-m", "pytest", "-q", "--import-mode=importlib",
    *(str(path) for path in test_files),
]
raise SystemExit(subprocess.run(command, cwd=REPOSITORY_ROOT, check=False).returncode)
