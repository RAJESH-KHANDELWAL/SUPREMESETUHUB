#!/usr/bin/env python3
"""Run the full offline Google ENGINE regression suite from any repository location."""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ENGINE_ROOT = Path(
    "backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem"
)
ROOT_TESTS = (
    ENGINE_ROOT / "official_catalog/test.py",
    ENGINE_ROOT / "google_official_data/test_manager.py",
    ENGINE_ROOT / "test_product_packages.py",
    ENGINE_ROOT / "test_google_engine_ecosystem.py",
    ENGINE_ROOT / "test_product_engine_registry.py",
    ENGINE_ROOT / "test_documented_product_runtime_adapters.py",
    ENGINE_ROOT / "test_operation_dispatcher.py",
    ENGINE_ROOT / "test_manager.py",
    ENGINE_ROOT / "test_ecosystem.py",
    ENGINE_ROOT / "test_product_catalog.py",
    ENGINE_ROOT / "test_runtime.py",
    ENGINE_ROOT / "test_orchestrator.py",
    ENGINE_ROOT / "test.py",
    ENGINE_ROOT / "test_google_provider_pipeline.py",
    Path("backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_engine_ecosystem/test_google_engine_ecosystem.py"),
    Path("backend/test/global_ecosystem/global_test_ecosystem/test_backend_global_engine_ecosystem/test_backend_global_engine_ecosystem.py"),
)


def find_repository_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / ENGINE_ROOT / "manager.py").is_file():
            return candidate
    raise FileNotFoundError("Repository root not found: Google ENGINE package is missing")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install-deps", action="store_true")
    args = parser.parse_args()
    try:
        root = find_repository_root(Path(__file__).resolve().parent)
    except FileNotFoundError as exc:
        print(f"GOOGLE ENGINE CI ERROR: {exc}", file=sys.stderr)
        return 2

    engine_root = root / ENGINE_ROOT
    missing = [str(path) for path in ROOT_TESTS if not (root / path).is_file()]
    if missing:
        print("GOOGLE ENGINE CI ERROR: Required root tests are missing:", file=sys.stderr)
        print("\n".join(f"  - {path}" for path in missing), file=sys.stderr)
        return 2

    packages = sorted(
        path for path in engine_root.iterdir()
        if path.is_dir()
        and path.name.startswith("google_")
        and path.name.endswith("_engine_ecosystem")
    )
    if len(packages) != 147:
        print(f"Expected 147 Google ENGINE packages, got {len(packages)}", file=sys.stderr)
        return 2
    package_tests = [
        path for package in packages
        for path in sorted(package.glob("test*.py")) if path.is_file()
    ]

    if args.install_deps:
        requirements = root / "backend" / "requirements.txt"
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", str(requirements)],
            cwd=root, check=False,
        )
        if result.returncode:
            return result.returncode

    tests = [str(path) for path in ROOT_TESTS + tuple(package_tests)]
    command = [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *tests]
    print("GOOGLE ENGINE CI")
    print(f"Repository: {root}")
    print(f"Product packages discovered: {len(packages)}")
    print(f"Product-specific test files: {len(package_tests)}")
    result = subprocess.run(command, cwd=root, check=False)
    print("GOOGLE ENGINE CI RESULT: " + ("PASS" if result.returncode == 0 else f"FAIL ({result.returncode})"))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
