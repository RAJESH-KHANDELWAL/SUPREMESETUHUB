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
    ENGINE_ROOT / "test_manager.py",
    ENGINE_ROOT / "test_ecosystem.py",
    ENGINE_ROOT / "test_product_catalog.py",
    ENGINE_ROOT / "test_runtime.py",
    ENGINE_ROOT / "test_orchestrator.py",
    ENGINE_ROOT / "test.py",
    ENGINE_ROOT / "test_google_engine_ecosystem.py",
    ENGINE_ROOT / "test_operation_dispatcher.py",
    ENGINE_ROOT / "test_product_engine_registry.py",
    ENGINE_ROOT / "test_documented_product_runtime_adapters.py",
    ENGINE_ROOT / "official_catalog" / "test.py",
    ENGINE_ROOT / "google_official_data" / "test_manager.py",
    ENGINE_ROOT / "google_provider_engine_ecosystem" / "test_provider_engine.py",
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

    mirror_pairs = (
        (
            root / "ci_google_engine_ecosystem/ci_google_engine_ecosystem.py",
            root / "backend/ci_google_engine_ecosystem/ci_google_engine_ecosystem.py",
        ),
        (
            root / "ci_google_engine_ecosystem/ci_google_engine_ecosystem.php",
            root / "backend/ci_google_engine_ecosystem/ci_google_engine_ecosystem.php",
        ),
        (
            root / "ci_google_engine_ecosystem/README.md",
            root / "backend/ci_google_engine_ecosystem/README.md",
        ),
    )
    for primary, mirror in mirror_pairs:
        if not primary.is_file() or not mirror.is_file():
            print(
                f"GOOGLE ENGINE CI ERROR: Mirrored CI file is missing: {primary} / {mirror}",
                file=sys.stderr,
            )
            return 2
        if primary.read_bytes() != mirror.read_bytes():
            print(
                f"GOOGLE ENGINE CI ERROR: Mirrored CI files differ: {primary} / {mirror}",
                file=sys.stderr,
            )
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
    package_tests = [
        test_file
        for package in packages
        for test_file in (package / "test_manager.py", package / "test.py")
    ]
    missing_package_tests = [str(path.relative_to(root)) for path in package_tests if not path.is_file()]
    if missing_package_tests:
        print("GOOGLE ENGINE CI ERROR: Product package smoke tests are missing:", file=sys.stderr)
        print("\n".join(f"  - {path}" for path in missing_package_tests), file=sys.stderr)
        return 2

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
    print(f"Product package contract and smoke tests: {len(package_tests)}")
    result = subprocess.run(command, cwd=root, check=False)
    if result.returncode:
        print(f"GOOGLE ENGINE CI RESULT: FAIL ({result.returncode})")
        return result.returncode

    compile_result = subprocess.run(
        [sys.executable, "-m", "compileall", "-q", str(ENGINE_ROOT)],
        cwd=root,
        check=False,
    )
    if compile_result.returncode:
        print("GOOGLE ENGINE CI RESULT: FAIL (Python compilation)", file=sys.stderr)
        return compile_result.returncode

    print("GOOGLE ENGINE CI RESULT: PASS (tests + Python compilation)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
