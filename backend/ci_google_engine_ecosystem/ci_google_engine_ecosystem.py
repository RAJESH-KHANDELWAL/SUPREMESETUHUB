#!/usr/bin/env python3
"""Run the offline Google ENGINE regression suite from any repository location."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

TEST_PATHS = (
    "backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/test_manager.py",
    "backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/test_ecosystem.py",
    "backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/test_product_catalog.py",
    "backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/test_runtime.py",
)


def find_repository_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / TEST_PATHS[0]).is_file():
            return candidate
    raise FileNotFoundError("Repository root not found: Google ENGINE test suite is missing")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install-deps", action="store_true")
    args = parser.parse_args()
    try:
        root = find_repository_root(Path(__file__).resolve().parent)
    except FileNotFoundError as exc:
        print(f"GOOGLE ENGINE CI ERROR: {exc}", file=sys.stderr)
        return 2

    missing = [path for path in TEST_PATHS if not (root / path).is_file()]
    if missing:
        print("GOOGLE ENGINE CI ERROR: Required tests are missing:", file=sys.stderr)
        print("\n".join(f"  - {path}" for path in missing), file=sys.stderr)
        return 2

    if args.install_deps:
        requirements = root / "backend" / "requirements.txt"
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", str(requirements)],
            cwd=root, check=False,
        )
        if result.returncode:
            return result.returncode

    command = [sys.executable, "-m", "pytest", "-q", *TEST_PATHS]
    print("GOOGLE ENGINE CI")
    print(f"Repository: {root}")
    print(f"Test files: {len(TEST_PATHS)}")
    result = subprocess.run(command, cwd=root, check=False)
    print("GOOGLE ENGINE CI RESULT: " + ("PASS" if result.returncode == 0 else f"FAIL ({result.returncode})"))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
