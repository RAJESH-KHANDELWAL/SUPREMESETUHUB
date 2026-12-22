"""Generic Root <-> Frontend layer connection verifier."""
from pathlib import Path
import json
import sys

LAYER_DIRS = {
    "ci": "continuous_integration",
    "workflow": "workflow",
    "test": "test",
    "py": "py",
    "php": "php",
}
GLOBAL_DIRS = {
    "ci": "global_continuous_integration_ecosystem",
    "workflow": "global_workflow_ecosystem",
    "test": "global_test_ecosystem",
    "py": "global_py_ecosystem",
    "php": "global_php_ecosystem",
}


def find_repository_root():
    for candidate in Path(__file__).resolve().parents:
        if (candidate / ".git").is_dir():
            return candidate
        if all((candidate / marker).is_dir() for marker in ("backend", "foundation", "frontend")):
            return candidate
    return None


def check_connection():
    connection_name = Path(__file__).resolve().parent.name
    prefix, separator, remainder = connection_name.partition("_")
    if not separator or prefix not in LAYER_DIRS or "_to_" not in remainder or not remainder.endswith("_connected"):
        return {"status": "FAIL", "connection": connection_name, "reason": "Connection folder name does not match the required naming convention"}
    source_token, target_token = remainder[:-len("_connected")].rsplit("_to_", 1)
    source_side = "root" if source_token.startswith("root_") else "frontend" if source_token.startswith("frontend_") else None
    target_side = "root" if target_token.startswith("root_") else "frontend" if target_token.startswith("frontend_") else None
    if source_side is None or target_side is None or source_side == target_side:
        return {"status": "FAIL", "connection": connection_name, "reason": "Expected one Root endpoint and one Frontend endpoint"}
    layer_dir = LAYER_DIRS[prefix]
    is_global = "_global_" in remainder
    relative_layer = f"{layer_dir}/global_ecosystem/{GLOBAL_DIRS[prefix]}" if is_global else layer_dir
    source_relative = relative_layer if source_side == "root" else f"frontend/{relative_layer}"
    target_relative = relative_layer if target_side == "root" else f"frontend/{relative_layer}"
    root = find_repository_root()
    if root is None:
        return {"status": "FAIL", "connection": connection_name, "reason": "Repository root not found"}
    source_dir, target_dir = root / source_relative, root / target_relative
    source_connection, target_connection = source_dir / connection_name, target_dir / connection_name
    required_files = (f"{connection_name}.py", f"{connection_name}.php")
    missing = []
    for path in (source_dir, target_dir, source_connection, target_connection):
        if not path.is_dir():
            missing.append(str(path.relative_to(root)))
    for folder in (source_connection, target_connection):
        for filename in required_files:
            if not (folder / filename).is_file():
                missing.append(str((folder / filename).relative_to(root)))
    return {
        "status": "PASS" if not missing else "FAIL",
        "connection": connection_name,
        "source": source_relative,
        "target": target_relative,
        "verified_files": list(required_files),
        "missing": missing,
    }


if __name__ == "__main__":
    result = check_connection()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["status"] == "PASS" else 1)
