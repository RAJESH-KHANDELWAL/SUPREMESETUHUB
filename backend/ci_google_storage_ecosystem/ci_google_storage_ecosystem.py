#!/usr/bin/env python3
"""Run the offline Google STORAGE ecosystem regression suite."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

STORAGE_ROOT = Path(
    "backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem"
)
TEST_ROOT = STORAGE_ROOT / "tests"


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

    test_dir = root / TEST_ROOT
    required = (test_dir / "test_foundation.py", test_dir / "test_taxonomy.py")
    missing = [str(path.relative_to(root)) for path in required if not path.is_file()]
    if missing:
        print("GOOGLE STORAGE CI ERROR: Required tests are missing:", file=sys.stderr)
        print("\n".join(f"  - {path}" for path in missing), file=sys.stderr)
        return 2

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
        *(str(path) for path in required),
    ]
    print("GOOGLE STORAGE CI")
    print(f"Repository: {root}")
    print(f"Test files: {len(required)}")
    result = subprocess.run(command, cwd=root, check=False)
    print("GOOGLE STORAGE CI RESULT: " + ("PASS" if result.returncode == 0 else f"FAIL ({result.returncode})"))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
