#!/usr/bin/env python3
"""Run the repository offline Google Core regression suite.

Mirrored in both CI directories. Run from repository root with either:
    python continuous_integration/ci_google_core_ecosystem/ci_google_core_ecosystem.py
    python backend/continuous_integration/ci_google_core_ecosystem/ci_google_core_ecosystem.py
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

TEST_PATHS = (
    "backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/test_google_core_domains.py",
    "backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/test_google_product_parity.py",
    "backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/test_scaffold_google_official_products.py",
    "backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/tests/test_four_layer_runtime.py",
    "backend/test/test_google_core_ecosystem.py",
    "backend/test/global_ecosystem/global_test_ecosystem/py/global_ecosystem/global_py_ecosystem/test_google_core_ecosystem.py",
    "backend/global_ecosystem/google_ecosystem/test_official_inventory.py",
    "backend/global_ecosystem/google_ecosystem/test_official_source_sync.py",
)


def find_repository_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / "backend" / "test" / "test_google_core_ecosystem.py").is_file():
            return candidate
    raise FileNotFoundError(
        "Repository root not found: expected backend/test/test_google_core_ecosystem.py"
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

    missing = [path for path in TEST_PATHS if not (repo_root / path).is_file()]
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

    command = [python, "-m", "pytest", "-q", *TEST_PATHS]
    print("GOOGLE CORE CI")
    print(f"Repository: {repo_root}")
    print("Test groups: 7")
    print("Command:", " ".join(command))
    result = subprocess.run(command, cwd=repo_root, check=False)
    if result.returncode == 0:
        print("GOOGLE CORE CI RESULT: PASS")
    else:
        print(f"GOOGLE CORE CI RESULT: FAIL (exit code {result.returncode})")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
