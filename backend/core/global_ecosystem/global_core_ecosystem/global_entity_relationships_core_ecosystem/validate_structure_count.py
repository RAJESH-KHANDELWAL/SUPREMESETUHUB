#!/usr/bin/env python3
"""Validate CORE ecosystem file and directory minimums independently."""
from __future__ import annotations
import argparse
import json
from pathlib import Path

TARGET_FILES = 2468
TARGET_DIRECTORIES = 2468

def count_entries(root: Path) -> dict[str, int]:
    if not root.is_dir():
        raise SystemExit(f"Ecosystem root does not exist: {root}")
    files = 0
    directories = 1  # Include this ecosystem root.
    for path in root.rglob("*"):
        if path.is_symlink():
            files += 1
        elif path.is_dir():
            directories += 1
        elif path.is_file():
            files += 1
    return {
        "files": files,
        "directories": directories,
        "total_entries": files + directories,
        "remaining_files_to_minimum": max(0, TARGET_FILES - files),
        "remaining_directories_to_minimum": max(0, TARGET_DIRECTORIES - directories),
    }

def main() -> int:
    parser = argparse.ArgumentParser(description="Validate CORE ecosystem structure.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--allow-below-target", action="store_true")
    args = parser.parse_args()
    result = count_entries(args.root.resolve())
    result.update({
        "ecosystem": "CORE",
        "minimum_files": TARGET_FILES,
        "minimum_directories_including_root": TARGET_DIRECTORIES,
        "minimum_total_entries": TARGET_FILES + TARGET_DIRECTORIES,
    })
    print(json.dumps(result, indent=2))
    passed = (
        result["files"] >= TARGET_FILES
        and result["directories"] >= TARGET_DIRECTORIES
    )
    return 0 if passed or args.allow_below_target else 1

if __name__ == "__main__":
    raise SystemExit(main())
