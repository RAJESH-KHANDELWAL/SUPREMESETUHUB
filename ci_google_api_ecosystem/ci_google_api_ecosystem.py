#!/usr/bin/env python3
"""Run the standalone offline Google API Ecosystem regression suite.

Run from the repository root with either:
    python ci_google_api_ecosystem/ci_google_api_ecosystem.py
    python backend/ci_google_api_ecosystem/ci_google_api_ecosystem.py
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

API_ROOT = Path(
    "backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem"
)
TEST_PATHS = (
    API_ROOT / "test.py",
    API_ROOT,
    Path("backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/product_ecosystem_index.json"),
)


def find_repository_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / API_ROOT / "README.md").is_file():
            return candidate
    raise FileNotFoundError(
        "Repository root not found: expected " + str(API_ROOT / "README.md")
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
        print(f"GOOGLE API CI ERROR: {exc}", file=sys.stderr)
        return 2

    mirror_pairs = (
        (
            repo_root / "ci_google_api_ecosystem/ci_google_api_ecosystem.py",
            repo_root / "backend/ci_google_api_ecosystem/ci_google_api_ecosystem.py",
        ),
        (
            repo_root / "ci_google_api_ecosystem/ci_google_api_ecosystem.php",
            repo_root / "backend/ci_google_api_ecosystem/ci_google_api_ecosystem.php",
        ),
    )
    for primary, mirror in mirror_pairs:
        if not primary.is_file() or not mirror.is_file():
            print(f"GOOGLE API CI ERROR: Mirrored CI runner is missing: {primary} / {mirror}", file=sys.stderr)
            return 2
        if primary.read_bytes() != mirror.read_bytes():
            print(f"GOOGLE API CI ERROR: CI runner copies differ: {primary} / {mirror}", file=sys.stderr)
            return 2

    api_root = repo_root / API_ROOT
    required = [
        api_root / "README.md",
        api_root / "test.py",
        api_root / "test_google_api_ecosystem.py",
        repo_root / TEST_PATHS[2],
    ]
    missing = [str(path.relative_to(repo_root)) for path in required if not path.is_file()]
    if missing:
        print("GOOGLE API CI ERROR: Required files are missing:", file=sys.stderr)
        for path in missing:
            print(f"  - {path}", file=sys.stderr)
        return 2

    if args.install_deps:
        requirements = repo_root / "backend" / "requirements.txt"
        install = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", str(requirements), "pytest>=8.0,<9.0"],
            cwd=repo_root,
            check=False,
        )
        if install.returncode:
            print("GOOGLE API CI ERROR: Dependency installation failed.", file=sys.stderr)
            return install.returncode

    command = [
        sys.executable,
        "-m",
        "pytest",
        "-q",
        str(api_root / "test.py"),
        str(api_root),
    ]
    print("GOOGLE API ECOSYSTEM CI")
    print(f"Repository: {repo_root}")
    print("Coverage: provider tests, 129-product Core parity, package structure, product tests")
    print("Command:", " ".join(command))
    result = subprocess.run(command, cwd=repo_root, check=False)
    if result.returncode == 0:
        print("GOOGLE API ECOSYSTEM CI RESULT: PASS")
    else:
        print(f"GOOGLE API ECOSYSTEM CI RESULT: FAIL (exit code {result.returncode})")
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
