#!/usr/bin/env python3
"""Run the repository offline Google Core regression suite.

Run from the repository root with python backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_core_ecosystem/ci_google_core_ecosystem.py
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

CORE = "backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem"
TEST_ROOT = "backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py"
TEST_PATHS = (
    CORE,
    f"{TEST_ROOT}/py_google_core_ecosystem/test_google_core_ecosystem.py",
    f"{TEST_ROOT}/legacy_transfer/py_google_core_ecosystem/test_google_core_ecosystem.py",
    f"{TEST_ROOT}/test_official_inventory.py",
    f"{TEST_ROOT}/test_official_source_sync.py",
)


def find_repository_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / CORE / "manager.py").is_file():
            return candidate
    raise FileNotFoundError(
        "Repository root not found: expected Google Core manager"
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--install-deps",
        action="store_true",
        help="Install backend/requirements.txt before running the test suite.",
    )
    args = parser.parse_args()

    try:
        repo_root = find_repository_root(Path(__file__).resolve().parent)
    except FileNotFoundError as exc:
        print(f"CI ERROR: {exc}", file=sys.stderr)
        return 2

    missing = [path for path in TEST_PATHS if not (repo_root / path).exists()]
    if missing:
        print("CI ERROR: Required Google Core test files are missing:", file=sys.stderr)
        for path in missing:
            print(f"  - {path}", file=sys.stderr)
        return 2

    python = sys.executable
    if args.install_deps:
        requirements = repo_root / "backend" / "requirements.txt"
        install = subprocess.run(
            [python, "-m", "pip", "install", "-r", str(requirements)],
            cwd=repo_root,
            check=False,
        )
        if install.returncode:
            print("CI ERROR: Dependency installation failed.", file=sys.stderr)
            return install.returncode

    if shutil.which(python) is None and not Path(python).is_file():
        print(f"CI ERROR: Python executable not found: {python}", file=sys.stderr)
        return 2

    command = [python, "-m", "pytest", "-q", "--import-mode=importlib",
               "-o", "python_files=test_*.py test.py", *TEST_PATHS]
    print("GOOGLE CORE CI")
    print(f"Repository: {repo_root}")
    print(f"Test groups: {len(TEST_PATHS)}")
    print("Command:", " ".join(command))
    result = subprocess.run(command, cwd=repo_root, check=False)
    if result.returncode == 0:
        print("GOOGLE CORE CI RESULT: PASS")
    else:
        print(f"GOOGLE CORE CI RESULT: FAIL (exit code {result.returncode})")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
