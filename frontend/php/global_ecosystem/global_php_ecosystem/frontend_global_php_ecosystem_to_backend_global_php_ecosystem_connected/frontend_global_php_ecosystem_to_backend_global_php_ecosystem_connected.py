"""Validate the PHP global ecosystem connection: frontend_global_php_ecosystem_to_backend_global_php_ecosystem_connected."""
from pathlib import Path
import json

LAYER = "php"
LAYER_ROOT = "php/global_ecosystem/global_php_ecosystem"


def repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if all((parent / marker).is_dir() for marker in ("backend", "frontend", "foundation")):
            return parent
    raise RuntimeError("Repository root not found")


def check_connection() -> dict:
    name = Path(__file__).resolve().parent.name
    if name.endswith("_connected") and "_to_" in name:
        source_token, target_token = name[:-len("_connected")].split("_to_", 1)
    else:
        return {"status": "FAIL", "connection": name, "reason": "Invalid connection folder name"}
    source_side = "root" if source_token.startswith("root_") else "frontend" if source_token.startswith("frontend_") else None
    target_side = "root" if target_token.startswith("root_") else "frontend" if target_token.startswith("frontend_") else None
    if source_side is None or target_side is None or source_side == target_side:
        return {"status": "FAIL", "connection": name, "reason": "Expected one Root endpoint and one Frontend endpoint"}
    root = repository_root()
    source_relative = LAYER_ROOT if source_side == "root" else f"frontend/{LAYER_ROOT}"
    target_relative = LAYER_ROOT if target_side == "root" else f"frontend/{LAYER_ROOT}"
    source_dir, target_dir = root / source_relative, root / target_relative
    source_connection, target_connection = source_dir / name, target_dir / name
    required_files = (f"{name}.py", f"{name}.php")
    missing = []
    for directory in (source_dir, target_dir, source_connection, target_connection):
        if not directory.is_dir():
            missing.append(str(directory.relative_to(root)))
    for directory in (source_connection, target_connection):
        for filename in required_files:
            if not (directory / filename).is_file():
                missing.append(str((directory / filename).relative_to(root)))
    return {"status": "PASS" if not missing else "FAIL", "connection": name,
            "source": source_relative, "target": target_relative,
            "verified_files": list(required_files), "missing": missing}


def test_global_php_ecosystem_connection():
    result = check_connection()
    assert result["status"] == "PASS", json.dumps(result, indent=2)


if __name__ == "__main__":
    result = check_connection()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["status"] == "PASS" else 1)
