"""Collect public regressions once and retain independent Core cases."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[6]
TEST_ROOT = Path(__file__).resolve().parent


def suite_files():
    tests = [p for p in TEST_ROOT.rglob("test_*.py") if "legacy_transfer" not in p.relative_to(TEST_ROOT).parts]
    # Other legacy tests are exposed by the corresponding public Python modules.
    tests.append(TEST_ROOT / "legacy_transfer/py_google_core_ecosystem/test_google_core_ecosystem.py")
    return sorted(tests)


if __name__ == "__main__":
    command = [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib"]
    raise SystemExit(subprocess.call([*command, *map(str, suite_files())], cwd=ROOT))
