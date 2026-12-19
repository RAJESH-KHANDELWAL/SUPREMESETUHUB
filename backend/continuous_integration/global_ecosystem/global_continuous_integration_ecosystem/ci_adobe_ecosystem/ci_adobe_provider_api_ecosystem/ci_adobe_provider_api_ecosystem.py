#!/usr/bin/env python3
from pathlib import Path
import subprocess
import sys

ROOT = next(
    parent
    for parent in Path(__file__).resolve().parents
    if (parent / "backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem").is_dir()
)
TEST = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py/py_adobe_provider_api_ecosystem/test_adobe_provider_api_ecosystem.py"
if not TEST.is_file():
    print(f"Missing Adobe provider API Python test: {TEST}", file=sys.stderr)
    raise SystemExit(2)
raise SystemExit(subprocess.run([sys.executable, "-m", "pytest", "-q", str(TEST)], cwd=ROOT, check=False).returncode)
