"""Audit Google ENGINE package scaffold and exact mapping-matrix parity."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
REQUIRED = (
    "README.md",
    "catalog_scope.json",
    "manager.py",
    "manager.php",
    "test_manager.py",
    "test.py",
)
ROOT_REQUIRED = (
    "ENGINE_ARCHITECTURE.md",
    "engine_capability_taxonomy.json",
    "product_engine_mapping_matrix.json",
)


def audit_structure() -> dict[str, Any]:
    folders = sorted(
        path.name
        for path in ROOT.iterdir()
        if path.is_dir()
        and path.name.startswith("google_")
        and path.name.endswith("_engine_ecosystem")
    )
    missing = {
        folder: [name for name in REQUIRED if not (ROOT / folder / name).is_file()]
        for folder in folders
    }
    missing = {key: value for key, value in missing.items() if value}
    missing_root = [name for name in ROOT_REQUIRED if not (ROOT / name).is_file()]

    matrix_count = None
    matrix_error = None
    matrix_duplicate_packages: list[str] = []
    matrix_missing_folders: list[str] = []
    matrix_untracked_folders: list[str] = []
    declared_count_matches = False
    matrix_path = ROOT / "product_engine_mapping_matrix.json"

    if matrix_path.is_file():
        try:
            matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
            packages = matrix.get("packages", [])
            if not isinstance(packages, list):
                raise ValueError("matrix packages must be a list")
            names = [
                row.get("package")
                for row in packages
                if isinstance(row, dict) and isinstance(row.get("package"), str)
            ]
            if len(names) != len(packages):
                raise ValueError("every matrix package must be an object with a string package field")
            matrix_count = len(names)
            seen: set[str] = set()
            matrix_duplicate_packages = sorted(
                name for name in set(names)
                if names.count(name) > 1
            )
            seen.update(names)
            actual = set(folders)
            declared = set(names)
            matrix_missing_folders = sorted(actual - declared)
            matrix_untracked_folders = sorted(declared - actual)
            declared_count_matches = matrix.get("repository_package_count") == matrix_count
        except (OSError, json.JSONDecodeError, ValueError, AttributeError) as exc:
            matrix_error = str(exc)

    matrix_count_matches = matrix_count == len(folders)
    matrix_inventory_matches = (
        matrix_count_matches
        and not matrix_missing_folders
        and not matrix_untracked_folders
        and not matrix_duplicate_packages
        and declared_count_matches
    )
    status = (
        "ok"
        if folders
        and not missing
        and not missing_root
        and matrix_inventory_matches
        and not matrix_error
        else "incomplete"
    )
    return {
        "layer": "ENGINE",
        "folder_count": len(folders),
        "matrix_package_count": matrix_count,
        "matrix_count_matches": matrix_count_matches,
        "matrix_inventory_matches": matrix_inventory_matches,
        "matrix_declared_count_matches": declared_count_matches,
        "matrix_missing_folders": matrix_missing_folders,
        "matrix_untracked_folders": matrix_untracked_folders,
        "matrix_duplicate_packages": matrix_duplicate_packages,
        "required_package_files": list(REQUIRED),
        "missing_package_files": missing,
        "required_root_files": list(ROOT_REQUIRED),
        "missing_root_files": missing_root,
        "matrix_error": matrix_error,
        "status": status,
    }


if __name__ == "__main__":
    print(json.dumps(audit_structure(), indent=2))
