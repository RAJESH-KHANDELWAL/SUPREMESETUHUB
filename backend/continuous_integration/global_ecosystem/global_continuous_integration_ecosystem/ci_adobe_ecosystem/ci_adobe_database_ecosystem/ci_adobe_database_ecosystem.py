#!/usr/bin/env python3
from pathlib import Path
import subprocess, sys
ROOT = Path(__file__).resolve().parents[6]
TEST = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py/py_adobe_database_ecosystem/test_adobe_database_ecosystem.py"
if not TEST.is_file():
    print(f"Missing Adobe DATABASE test: {TEST}", file=sys.stderr); raise SystemExit(2)
raise SystemExit(subprocess.run([sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", str(TEST)], cwd=ROOT, check=False).returncode)
