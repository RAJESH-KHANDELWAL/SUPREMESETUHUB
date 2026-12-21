#!/usr/bin/env python3
"""Repository-level Adobe API test mirror; runs the canonical Backend suite."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[6]
BACKEND_TEST = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py/py_adobe_api_ecosystem/test_adobe_api_ecosystem.py"

def test_backend_adobe_api_contract_suite():
    result = subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", str(BACKEND_TEST)],
        cwd=ROOT,
        check=False,
    )
    assert result.returncode == 0

if __name__ == "__main__":
    raise SystemExit(subprocess.run(
        [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", __file__],
        cwd=ROOT,
        check=False,
    ).returncode)
