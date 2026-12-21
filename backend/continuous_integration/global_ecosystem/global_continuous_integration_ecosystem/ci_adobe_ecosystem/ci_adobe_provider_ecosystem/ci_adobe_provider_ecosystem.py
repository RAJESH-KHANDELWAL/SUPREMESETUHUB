#!/usr/bin/env python3
"""Run Adobe Provider Ecosystem offline Python and PHP contract tests."""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
PYTHON_TEST = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/py/py_adobe_provider_api_ecosystem/test_adobe_provider_api_ecosystem.py"
PHP_TEST = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/php/php_adobe_provider_api_ecosystem/test_adobe_provider_api_ecosystem.php"

def main() -> int:
    try:
        if not PYTHON_TEST.is_file() or not PHP_TEST.is_file():
            raise FileNotFoundError("Adobe provider API Python/PHP regression test file is missing")
        result = subprocess.run([sys.executable, "-m", "pytest", "-q", str(PYTHON_TEST)], cwd=ROOT, check=False)
        if result.returncode:
            raise RuntimeError(f"Adobe Provider Python regression tests failed: {result.returncode}")
        php = shutil.which("php")
        if not php:
            raise FileNotFoundError("PHP CLI is required for Adobe Provider PHP contract tests")
        result = subprocess.run([php, str(PHP_TEST)], cwd=ROOT, check=False)
        if result.returncode:
            raise RuntimeError(f"Adobe Provider PHP regression tests failed: {result.returncode}")
        print("ADOBE PROVIDER ECOSYSTEM CI: Python and PHP contract tests PASS")
        print("ADOBE PROVIDER ECOSYSTEM CI: offline only; no live Adobe API request was made")
        return 0
    except Exception as exc:
        print(f"ADOBE PROVIDER ECOSYSTEM CI: FAIL: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
