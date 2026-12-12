#!/usr/bin/env python3
"""Run Google Storage ecosystem offline tests from any repository location."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

STORAGE_ROOT = Path("backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem")
REGRESSION_TEST = Path("backend/test/global_ecosystem/global_test_ecosystem/py/global_ecosystem/global_py_ecosystem/test_google_storage_ecosystem.py")
TEST_PATHS = (
    STORAGE_ROOT / "test.py",
    STORAGE_ROOT / "official_catalog" / "test.py",
    REGRESSION_TEST,
    Path("backend/test/test_s3_storage_adapter.py"),
    Path("backend/test/test_storage_engine.py"),
    Path("backend/test/test_storage_http_api.py"),
)

def find_repository_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / STORAGE_ROOT / "manager.py").is_file():
            return candidate
    raise FileNotFoundError("Repository root not found: Google Storage manager.py is missing")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install-deps", action="store_true")
    args = parser.parse_args()
    try:
        root = find_repository_root(Path(__file__).resolve().parent)
    except FileNotFoundError as exc:
        print(f"GOOGLE STORAGE CI ERROR: {exc}", file=sys.stderr)
        return 2
    missing = [str(path) for path in TEST_PATHS if not (root / path).is_file()]
    if missing:
        print("GOOGLE STORAGE CI ERROR: Required tests are missing:", file=sys.stderr)
        print("\n".join(f"  - {path}" for path in missing), file=sys.stderr)
        return 2
    mirror_pairs = (
        (root / "continuous_integration/ci_google_ecosystem/ci_google_storage_ecosystem/ci_google_storage_ecosystem.py", root / "backend/continuous_integration/ci_google_ecosystem/ci_google_storage_ecosystem/ci_google_storage_ecosystem.py"),
        (root / "continuous_integration/ci_google_ecosystem/ci_google_storage_ecosystem/ci_google_storage_ecosystem.php", root / "backend/continuous_integration/ci_google_ecosystem/ci_google_storage_ecosystem/ci_google_storage_ecosystem.php"),
        (root / "continuous_integration/ci_google_ecosystem/ci_google_storage_ecosystem/README.md", root / "backend/continuous_integration/ci_google_ecosystem/ci_google_storage_ecosystem/README.md"),
    )
    for primary, mirror in mirror_pairs:
        if not primary.is_file() or not mirror.is_file() or primary.read_bytes() != mirror.read_bytes():
            print(f"GOOGLE STORAGE CI ERROR: CI mirror is missing or differs: {primary} / {mirror}", file=sys.stderr)
            return 2
    if args.install_deps:
        requirements = root / "backend" / "requirements.txt"
        result = subprocess.run([sys.executable, "-m", "pip", "install", "-r", str(requirements), "pytest>=8.0,<9.0"], cwd=root, check=False)
        if result.returncode:
            return result.returncode
    command = [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *(str(path) for path in TEST_PATHS)]
    print("GOOGLE STORAGE CI")
    print(f"Repository: {root}")
    print("Coverage: Google Storage manager, local JSON persistence, safe paths, catalog snapshot integrity")
    result = subprocess.run(command, cwd=root, check=False)
    print("GOOGLE STORAGE CI RESULT: " + ("PASS" if result.returncode == 0 else f"FAIL ({result.returncode})"))
    return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())
