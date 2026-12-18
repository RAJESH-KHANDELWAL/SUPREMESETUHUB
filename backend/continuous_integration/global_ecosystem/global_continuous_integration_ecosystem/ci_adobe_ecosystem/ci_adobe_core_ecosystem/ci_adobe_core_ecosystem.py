#!/usr/bin/env python3
"""Run the complete offline Adobe Core Python regression suite."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
CORE = ROOT / "backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem"
CENTRAL_TEST = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py/py_adobe_core_ecosystem/test_adobe_core_ecosystem.py"
TESTS = [
    CENTRAL_TEST,
    CORE / "test_adobe_core_ecosystem.py",
    CORE / "test_adobe_product_alias_registry.py",
    CORE / "test_official_adobe_catalogs.py",
    CORE / "tests",
]

missing = [str(path) for path in TESTS if not path.exists()]
if missing:
    print("Adobe Core CI ERROR: required test targets are missing:", file=sys.stderr)
    for path in missing:
        print(f"  - {path}", file=sys.stderr)
    raise SystemExit(2)

command = [
    sys.executable, "-m", "pytest", "-q", "--import-mode=importlib",
    *map(str, TESTS),
]
print("ADOBE CORE PYTHON CI")
print(f"Repository: {ROOT}")
print(f"Test targets: {len(TESTS)} (including the complete Core tests/ directory)")
result = subprocess.run(command, cwd=ROOT, check=False)
print("ADOBE CORE PYTHON CI RESULT: " + ("PASS" if result.returncode == 0 else f"FAIL ({result.returncode})"))
raise SystemExit(result.returncode)
