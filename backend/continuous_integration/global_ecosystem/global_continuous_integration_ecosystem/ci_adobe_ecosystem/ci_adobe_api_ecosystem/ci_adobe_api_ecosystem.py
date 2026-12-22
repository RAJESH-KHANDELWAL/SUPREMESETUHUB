#!/usr/bin/env python3
"""Run the complete offline Adobe API contract and shared-transport test suite."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[6]
API_ROOT = ROOT / "backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem"
TEST = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py/py_adobe_api_ecosystem/test_adobe_api_ecosystem.py"

if not API_ROOT.is_dir() or not TEST.is_file():
    print("Missing Adobe API package or global test entry point.", file=sys.stderr)
    raise SystemExit(2)

raise SystemExit(
    subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", str(API_ROOT), str(TEST)],
        cwd=ROOT,
        check=False,
    ).returncode
)
