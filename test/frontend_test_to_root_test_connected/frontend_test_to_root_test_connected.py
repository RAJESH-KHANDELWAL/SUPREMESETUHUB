"""Verify the Root <-> Frontend test-layer connection."""
from pathlib import Path
import json
import sys

CONNECTIONS = {
    "frontend_test_to_root_test_connected": ("frontend", "root"),
    "root_test_to_frontend_test_connected": ("root", "frontend"),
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
    if connection_name not in CONNECTIONS:
        return {
            "status": "FAIL",
            "connection": connection_name,
            "reason": "Unexpected connection folder name",
        }
    source_side, target_side = CONNECTIONS[connection_name]
    root = find_repository_root()
    if root is None:
        return {
            "status": "FAIL",
            "connection": connection_name,
            "reason": "Repository root not found",
        }
    source_relative = "test" if source_side == "root" else "frontend/test"
    target_relative = "test" if target_side == "root" else "frontend/test"
    source_connection = root / source_relative / connection_name
    target_connection = root / target_relative / connection_name
    required_files = (f"{connection_name}.php", f"{connection_name}.py")
    missing = []
    for path in (root / source_relative, root / target_relative, source_connection, target_connection):
        if not path.is_dir():
            missing.append(str(path.relative_to(root)))
    for folder in (source_connection, target_connection):
        for filename in required_files:
            path = folder / filename
            if not path.is_file():
                missing.append(str(path.relative_to(root)))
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
