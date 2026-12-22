#!/usr/bin/env python3
"""Run the complete Adobe ecosystem Python test collection."""
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[6]
PYTHON_SUITE = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/py/global_ecosystem/global_py_ecosystem/py_adobe_ecosystem/py_adobe_ecosystem.py"
PHP_SUITE = ROOT / "backend/test/global_ecosystem/global_test_ecosystem/php/global_ecosystem/global_php_ecosystem/php_adobe_ecosystem/php_adobe_ecosystem.php"


def main() -> int:
    try:
        if not PYTHON_SUITE.is_file() or not PHP_SUITE.is_file():
            raise FileNotFoundError("Canonical Adobe ecosystem Python/PHP suite runner is missing")
        result = subprocess.run([sys.executable, str(PYTHON_SUITE)], cwd=ROOT, check=False)
        if result.returncode:
            raise RuntimeError(f"Adobe ecosystem Python tests failed: {result.returncode}")
        php = shutil.which("php")
        if not php:
            raise FileNotFoundError("PHP CLI is required for Adobe ecosystem PHP tests")
        result = subprocess.run([php, str(PHP_SUITE)], cwd=ROOT, check=False)
        if result.returncode:
            raise RuntimeError(f"Adobe ecosystem PHP tests failed: {result.returncode}")
        print("ADOBE ECOSYSTEM CI: Python and PHP suites PASS")
        print("ADOBE ECOSYSTEM CI: offline contract tests only; no live Adobe API request was made")
        return 0
    except Exception as exc:
        print(f"ADOBE ECOSYSTEM CI: FAIL: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
