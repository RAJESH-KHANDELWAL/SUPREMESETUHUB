#!/usr/bin/env python3
"""Run the offline Google CLOUD catalogue, category and product-record tests."""
from __future__ import annotations
import argparse
import subprocess
import sys
from pathlib import Path

CLOUD_ROOT = Path("backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem")
PROVIDER_ROOT = Path("backend/global_ecosystem/google_ecosystem/google_cloud_ecosystem")
ROOT_TESTS = (
    CLOUD_ROOT / "test.py",
    CLOUD_ROOT / "test_manager.py",
    CLOUD_ROOT / "test_product_catalog.py",
    CLOUD_ROOT / "test_structure.py",
    PROVIDER_ROOT / "test_manager.py",
    Path("backend/test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/py/py_google_cloud_ecosystem/test_google_cloud_ecosystem.py"),
)

def find_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / CLOUD_ROOT / "manager.py").is_file():
            return candidate
    raise FileNotFoundError("Repository root or Google CLOUD manager.py is missing")

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install-deps", action="store_true")
    args = parser.parse_args()
    try:
        root = find_root(Path(__file__).resolve().parent)
    except FileNotFoundError as exc:
        print(f"GOOGLE CLOUD CI ERROR: {exc}", file=sys.stderr)
        return 2
    cloud_root = root / CLOUD_ROOT
    missing = [str(p) for p in ROOT_TESTS if not (root / p).is_file()]
    # Ignore Python cache and other internal directories created during CI discovery.
    categories = sorted(
        p for p in (cloud_root / "categories").iterdir()
        if p.is_dir() and not p.name.startswith("__")
    )
    package_tests = []
    for category in categories:
        package_tests.append(category / "test.py")
        package_tests.extend(
            product / "test.py"
            for product in sorted(category.iterdir())
            if product.is_dir() and not product.name.startswith("__")
        )
    missing.extend(str(p.relative_to(root)) for p in package_tests if not p.is_file())
    if missing:
        print("GOOGLE CLOUD CI ERROR: Required tests are missing:", file=sys.stderr)
        print("\n".join(f"  - {p}" for p in missing), file=sys.stderr)
        return 2
    for name in ("ci_google_cloud_ecosystem.py", "ci_google_cloud_ecosystem.php", "README.md"):
        a = root / "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_cloud_ecosystem" / name
        b = root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_google_ecosystem/ci_google_cloud_ecosystem" / name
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
            print(f"GOOGLE CLOUD CI ERROR: Invalid root delegation or README mismatch: {a} / {b}", file=sys.stderr)
            return 2
    if args.install_deps:
        result = subprocess.run([sys.executable, "-m", "pip", "install", "-r", str(root / "backend/requirements.txt"), "pytest>=8.0,<9.0"], cwd=root, check=False)
        if result.returncode:
            return result.returncode
    tests = [str(p) for p in ROOT_TESTS + tuple(package_tests)]
    print("GOOGLE CLOUD CI")
    print(f"Documentation categories discovered: {len(categories)}")
    print(f"Category and product-record tests: {len(package_tests)}")
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *tests], cwd=root, check=False)
    print("GOOGLE CLOUD CI RESULT: " + ("PASS" if result.returncode == 0 else f"FAIL ({result.returncode})"))
    return result.returncode

if __name__ == "__main__":
    raise SystemExit(main())
