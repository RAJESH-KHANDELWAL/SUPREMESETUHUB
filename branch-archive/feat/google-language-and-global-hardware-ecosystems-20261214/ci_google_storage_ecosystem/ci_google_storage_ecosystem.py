#!/usr/bin/env python3
"""Run the complete offline Google STORAGE regression and integrity checks."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

STORAGE_ROOT = Path("backend/storage/global_ecosystem/global_storage_ecosystem")
GOOGLE_STORAGE_ROOT = STORAGE_ROOT / "google_storage_ecosystem"
TESTS = (
    GOOGLE_STORAGE_ROOT / "tests",
    GOOGLE_STORAGE_ROOT / "test.py",
    GOOGLE_STORAGE_ROOT / "google_official_data" / "test_manager.py",
    GOOGLE_STORAGE_ROOT / "google_provider_storage_ecosystem" / "test_provider_storage.py",
    STORAGE_ROOT / "test_ecosystem.py",
    STORAGE_ROOT / "test_registry.py",
)


def find_repository_root(start: Path) -> Path:
    for candidate in (start, *start.parents):
        if (candidate / STORAGE_ROOT / "google_storage_ecosystem" / "manager.py").is_file():
            return candidate
    raise FileNotFoundError("Repository root not found: Google STORAGE package is missing")


def run(command: list[str], cwd: Path) -> int:
    return subprocess.run(command, cwd=cwd, check=False).returncode


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install-deps", action="store_true")
    args = parser.parse_args()
    try:
        root = find_repository_root(Path(__file__).resolve().parent)
    except FileNotFoundError as exc:
        print(f"GOOGLE STORAGE CI ERROR: {exc}", file=sys.stderr)
        return 2

    mirrors = (
        ("ci_google_storage_ecosystem/ci_google_storage_ecosystem.py",
         "backend/ci_google_storage_ecosystem/ci_google_storage_ecosystem.py"),
        ("ci_google_storage_ecosystem/ci_google_storage_ecosystem.php",
         "backend/ci_google_storage_ecosystem/ci_google_storage_ecosystem.php"),
        ("ci_google_storage_ecosystem/README.md",
         "backend/ci_google_storage_ecosystem/README.md"),
    )
    for primary, mirror in mirrors:
        a, b = root / primary, root / mirror
        if not a.is_file() or not b.is_file() or a.read_bytes() != b.read_bytes():
            print(f"GOOGLE STORAGE CI ERROR: Missing or mismatched mirrored CI files: {primary} / {mirror}", file=sys.stderr)
            return 2

    missing = [str(path) for path in TESTS if not (root / path).exists()]
    if missing:
        print("GOOGLE STORAGE CI ERROR: Required test paths are missing:", *missing, sep="\n", file=sys.stderr)
        return 2

    if args.install_deps:
        result = run([sys.executable, "-m", "pip", "install", "pytest>=8.0,<9.0"], root)
        if result:
            return result

    print("GOOGLE STORAGE CI: offline regression tests")
    command = [sys.executable, "-m", "pytest", "-q", "--import-mode=importlib", *[str(p) for p in TESTS]]
    result = run(command, root)
    if result:
        print(f"GOOGLE STORAGE CI RESULT: FAIL (pytest {result})", file=sys.stderr)
        return result

    print("GOOGLE STORAGE CI: Python compilation")
    result = run([sys.executable, "-m", "compileall", "-q", str(STORAGE_ROOT)], root)
    if result:
        print("GOOGLE STORAGE CI RESULT: FAIL (Python compilation)", file=sys.stderr)
        return result

    print("GOOGLE STORAGE CI: catalog JSON validation")
    json_files = (
        GOOGLE_STORAGE_ROOT / "ecosystem_manifest.json",
        GOOGLE_STORAGE_ROOT / "category_index.json",
        GOOGLE_STORAGE_ROOT / "taxonomy" / "google_storage_taxonomy.json",
    )
    try:
        for path in json_files:
            with (root / path).open(encoding="utf-8") as stream:
                json.load(stream)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"GOOGLE STORAGE CI ERROR: Invalid catalog JSON: {exc}", file=sys.stderr)
        return 2

    print("GOOGLE STORAGE CI: provider boundary validation")
    check = """
from backend.storage.global_ecosystem.global_storage_ecosystem.google_storage_ecosystem import GoogleStorageEcosystem
service = GoogleStorageEcosystem()
health = service.health()
assert health["success"] is True, health
assert health["external_connection_verified"] is False, health
description = service.describe()
assert description["storage_operations_enabled"] is False, description
print("Catalog is valid; external provider connectivity is not claimed.")
"""
    result = subprocess.run([sys.executable, "-c", check], cwd=root, check=False).returncode
    if result:
        print("GOOGLE STORAGE CI RESULT: FAIL (provider boundary)", file=sys.stderr)
        return result

    print("GOOGLE STORAGE CI RESULT: PASS (tests + compilation + JSON + provider boundary)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
