#!/usr/bin/env python3
"""Run the backend-owned offline ENGINE ecosystem regression suite."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ENGINE_ROOT = "backend/engine/global_ecosystem/global_engine_ecosystem"
TEST_PATHS = (
    "backend/test/global_ecosystem/global_test_ecosystem/test_global_engine_ecosystem/test_global_engine_ecosystem.py",
    "backend/test/global_ecosystem/global_test_ecosystem/test_global_provider_engine_ecosystem/test_global_provider_engine_ecosystem.py",
    "backend/test/test_global_supreme_ecosystem_catalog.py",
)


def find_repository_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / ENGINE_ROOT / "manager.py").is_file():
            return candidate
    raise FileNotFoundError(f"Repository root not found: expected {ENGINE_ROOT}/manager.py")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install-deps", action="store_true",
                        help="Install backend/requirements.txt and pytest before testing.")
    args = parser.parse_args()
    try:
        root = find_repository_root(Path(__file__).resolve().parent)
    except FileNotFoundError as exc:
        print(f"GLOBAL ENGINE CI ERROR: {exc}", file=sys.stderr)
        return 2

    missing = [p for p in TEST_PATHS if not (root / p).is_file()]
    if missing:
        print("GLOBAL ENGINE CI ERROR: Required backend test files are missing:", file=sys.stderr)
        for path in missing:
            print(f"  - {path}", file=sys.stderr)
        return 2

    if args.install_deps:
        install = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r",
             str(root / "backend/requirements.txt"), "pytest>=8.0,<9.0"],
            cwd=root, check=False,
        )
        if install.returncode:
            print("GLOBAL ENGINE CI ERROR: Dependency installation failed.", file=sys.stderr)
            return install.returncode

    command = [sys.executable, "-m", "pytest", "-q", *TEST_PATHS]
    print("BACKEND GLOBAL ENGINE ECOSYSTEM CI")
    print(f"Repository: {root}")
    print("Coverage: engine catalog, provider hierarchy, package completeness, layer isolation, master catalog")
    print("Command:", " ".join(command))
    result = subprocess.run(command, cwd=root, check=False)
    if result.returncode:
        print(f"BACKEND GLOBAL ENGINE ECOSYSTEM CI RESULT: FAIL (exit code {result.returncode})")
        return result.returncode

    compile_result = subprocess.run(
        [sys.executable, "-m", "compileall", "-q", ENGINE_ROOT],
        cwd=root, check=False,
    )
    if compile_result.returncode:
        print("BACKEND GLOBAL ENGINE ECOSYSTEM CI RESULT: FAIL (Python compilation)", file=sys.stderr)
        return compile_result.returncode
    print("BACKEND GLOBAL ENGINE ECOSYSTEM CI RESULT: PASS (pytest + Python compilation)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
