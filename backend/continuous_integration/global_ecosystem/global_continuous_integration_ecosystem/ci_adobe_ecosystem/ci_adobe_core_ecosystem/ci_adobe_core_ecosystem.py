#!/usr/bin/env python3
from pathlib import Path
import subprocess, sys
ROOT = Path(__file__).resolve().parents[6]
TEST_ROOT = ROOT / "backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/tests"
TESTS = [
    ROOT / "backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py/py_adobe_core_ecosystem/test_adobe_core_ecosystem.py",
    TEST_ROOT / "test_unmapped_product_managers.py",
]
missing = [str(path) for path in TESTS if not path.is_file()]
if missing:
    print("Missing Adobe CORE tests: " + ", ".join(missing), file=sys.stderr)
    raise SystemExit(2)
raise SystemExit(subprocess.run([sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *map(str, TESTS)], cwd=ROOT, check=False).returncode)
