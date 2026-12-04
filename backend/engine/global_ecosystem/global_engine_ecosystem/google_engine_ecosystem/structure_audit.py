"""Audit required files and source-mapping inventory in Google ENGINE packages."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
REQUIRED = ("README.md", "catalog_scope.json", "manager.py", "manager.php", "test_manager.py", "test.py")
ROOT_REQUIRED = ("ENGINE_ARCHITECTURE.md", "engine_capability_taxonomy.json", "product_engine_mapping_matrix.json")

def audit_structure():
    folders = sorted(
        p for p in ROOT.iterdir()
        if p.is_dir() and p.name.startswith("google_") and p.name.endswith("_engine_ecosystem")
    )
    missing = {
        p.name: [name for name in REQUIRED if not (p / name).is_file()]
        for p in folders
    }
    missing = {key: value for key, value in missing.items() if value}
    missing_root = [name for name in ROOT_REQUIRED if not (ROOT / name).is_file()]
    matrix_path = ROOT / "product_engine_mapping_matrix.json"
    matrix_count = None
    matrix_error = None
    if matrix_path.is_file():
        try:
            matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
            matrix_count = len(matrix.get("packages", []))
        except (OSError, json.JSONDecodeError) as exc:
            matrix_error = str(exc)
    count_matches = matrix_count == len(folders)
    status = "ok" if not missing and not missing_root and count_matches and not matrix_error else "incomplete"
    return {
        "layer": "ENGINE",
        "folder_count": len(folders),
        "matrix_package_count": matrix_count,
        "matrix_count_matches": count_matches,
        "required_package_files": list(REQUIRED),
        "missing_package_files": missing,
        "required_root_files": list(ROOT_REQUIRED),
        "missing_root_files": missing_root,
        "matrix_error": matrix_error,
        "status": status,
    }

if __name__ == "__main__":
    print(json.dumps(audit_structure(), indent=2))
