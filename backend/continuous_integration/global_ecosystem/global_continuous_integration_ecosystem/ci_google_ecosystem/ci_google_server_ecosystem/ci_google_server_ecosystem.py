#!/usr/bin/env python3
"""Run the offline Google SERVER ecosystem and all product namespace tests."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

SERVER_ROOT = Path("backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem")
PROVIDER_ROOT = Path("backend/global_ecosystem/google_ecosystem/google_server_ecosystem")
ROOT_TESTS = (
    SERVER_ROOT / "test.py",
    SERVER_ROOT / "test_manager.py",
    SERVER_ROOT / "test_product_catalog.py",
    SERVER_ROOT / "test_structure.py",
    PROVIDER_ROOT / "test_manager.py",
    Path("backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_server_ecosystem/test_google_server_ecosystem.py"),
)

def find_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / SERVER_ROOT / "manager.py").is_file():
            return candidate
    raise FileNotFoundError("Repository root or Google SERVER manager.py is missing")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install-deps", action="store_true")
    args = parser.parse_args()
    try:
        root = find_root(Path(__file__).resolve().parent)
    except FileNotFoundError as exc:
        print(f"GOOGLE SERVER CI ERROR: {exc}", file=sys.stderr)
        return 2
    server_root = root / SERVER_ROOT
    missing = [str(p) for p in ROOT_TESTS if not (root / p).is_file()]
    packages = sorted(p for p in server_root.iterdir() if p.is_dir() and p.name.startswith("google_") and p.name.endswith("_server_ecosystem"))
    package_tests = [test for package in packages for test in (package / "test_manager.py", package / "test.py")]
    missing.extend(str(p.relative_to(root)) for p in package_tests if not p.is_file())
    if missing:
        print("GOOGLE SERVER CI ERROR: Required tests are missing:", file=sys.stderr)
        print("\n".join(f"  - {p}" for p in missing), file=sys.stderr)
        return 2
    mirrors = (
        ("ci_google_server_ecosystem.py",),
        ("ci_google_server_ecosystem.php",),
        ("README.md",),
    )
    for (name,) in mirrors:
        a = root / "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_server_ecosystem" / name
        b = root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_server_ecosystem" / name
        if not a.is_file() or not b.is_file():
            print(f"Missing CI entry point: {a} or {b}", file=sys.stderr)
            return 2
        # Root scripts delegate to the backend. Only the documentation is mirrored.
        if name == "README.md":
            valid = a.read_bytes() == b.read_bytes()
        else:
            wrapper = a.read_text(encoding="utf-8")
            target = b.relative_to(root).as_posix()
            if name.endswith(".py"):
                valid = "runpy.run_path" in wrapper and all(
                    f'"{part}"' in wrapper for part in b.relative_to(root).parts
                )
            else:
                valid = target in wrapper and "proc_open" in wrapper
        if not valid:
            print(f"GOOGLE SERVER CI ERROR: Invalid root delegation or README mismatch: {a} / {b}", file=sys.stderr)
            return 2
    if args.install_deps:
        result = subprocess.run([sys.executable, "-m", "pip", "install", "-r", str(root / "backend/requirements.txt"), "pytest>=8.0,<9.0"], cwd=root, check=False)
        if result.returncode:
            return result.returncode
    tests = [str(p) for p in ROOT_TESTS + tuple(package_tests)]
    print("GOOGLE SERVER CI")
    print(f"Product namespaces discovered: {len(packages)}")
    print(f"Product package smoke tests: {len(package_tests)}")
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *tests], cwd=root, check=False)
    print("GOOGLE SERVER CI RESULT: " + ("PASS" if result.returncode == 0 else f"FAIL ({result.returncode})"))
    return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())
