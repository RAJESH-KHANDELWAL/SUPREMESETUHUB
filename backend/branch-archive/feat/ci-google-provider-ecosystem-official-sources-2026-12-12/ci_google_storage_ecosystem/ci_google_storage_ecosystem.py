#!/usr/bin/env python3
"""Run the full offline Google STORAGE ecosystem regression suite."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

STORAGE_ROOT = Path(
    "backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem"
)
TEST_ROOT = STORAGE_ROOT / "tests"
REQUIRED_TESTS = (
    TEST_ROOT / "test_foundation.py",
    TEST_ROOT / "test_taxonomy.py",
)
ROOT_TESTS = (STORAGE_ROOT / "test.py",)


def find_repository_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / STORAGE_ROOT / "service.py").is_file():
            return candidate
    raise FileNotFoundError("Repository root not found: Google STORAGE package is missing")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install-deps", action="store_true")
    args = parser.parse_args()

    try:
        root = find_repository_root(Path(__file__).resolve().parent)
    except FileNotFoundError as exc:
        print(f"GOOGLE STORAGE CI ERROR: {exc}", file=sys.stderr)
        return 2

    required = [root / path for path in REQUIRED_TESTS + ROOT_TESTS]
    missing = [str(path.relative_to(root)) for path in required if not path.is_file()]
    if missing:
        print("GOOGLE STORAGE CI ERROR: Required tests are missing:", file=sys.stderr)
        print("\n".join(f"  - {path}" for path in missing), file=sys.stderr)
        return 2

    discovered = sorted(
        path for path in (root / STORAGE_ROOT).rglob("test*.py")
        if path.is_file() and path not in required
    )
    tests = [*required, *discovered]

    if args.install_deps:
        requirements = root / "backend" / "requirements.txt"
        if requirements.is_file():
            result = subprocess.run(
                [sys.executable, "-m", "pip", "install", "-r", str(requirements)],
                cwd=root, check=False,
            )
            if result.returncode:
                return result.returncode

    command = [
        sys.executable, "-m", "pytest", "-q", "--import-mode=importlib",
        *(str(path.relative_to(root)) for path in tests),
    ]
    print("GOOGLE STORAGE CI")
    print(f"Repository: {root}")
    import json
    package_root = root / STORAGE_ROOT
    canonical_index = json.loads((package_root / "category_index.json").read_text(encoding="utf-8"))
    supplemental_index = json.loads((package_root / "supplemental_storage_namespaces.json").read_text(encoding="utf-8"))
    package_folders = [
        path for path in package_root.iterdir()
        if path.is_dir()
        and path.name.startswith("google_")
        and path.name.endswith("_storage_ecosystem")
    ]
    print(f"Canonical taxonomy categories: {canonical_index.get('category_folder_count', 0)}")
    print(f"Supplemental repository namespaces: {len(supplemental_index.get('folders', []))}")
    print(f"Actual category package folders discovered: {len(package_folders)}")
    print(f"Required root test files: {len(required)}")
    print(f"Discovered package test files: {len(discovered)}")
    print(f"Total test files: {len(tests)}")
    result = subprocess.run(command, cwd=root, check=False)
    print("GOOGLE STORAGE CI RESULT: " + ("PASS" if result.returncode == 0 else f"FAIL ({result.returncode})"))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
