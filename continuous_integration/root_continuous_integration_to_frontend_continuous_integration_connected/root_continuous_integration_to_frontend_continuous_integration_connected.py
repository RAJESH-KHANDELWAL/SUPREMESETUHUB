"""Verify the Frontend to Root CI connection."""
from pathlib import Path
import json

CONNECTION_NAME = "root_continuous_integration_to_frontend_continuous_integration_connected"
SOURCE_SIDE = "root"
TARGET_SIDE = "frontend"


def find_repository_root():
    for candidate in Path(__file__).resolve().parents:
        if (candidate / ".git").is_dir():
            return candidate
        if all((candidate / marker).is_dir() for marker in ("backend", "foundation", "frontend")):
            return candidate
    return None


def check_connection():
    root = find_repository_root()
    if root is None:
        return {"status": "FAIL", "connection": CONNECTION_NAME, "reason": "Repository root not found"}

    layer = Path("continuous_integration")
    source_relative = layer if SOURCE_SIDE == "root" else Path("frontend") / layer
    target_relative = layer if TARGET_SIDE == "root" else Path("frontend") / layer
    source_dir = root / source_relative / CONNECTION_NAME
    target_dir = root / target_relative / CONNECTION_NAME
    required_files = (f"{CONNECTION_NAME}.py", f"{CONNECTION_NAME}.php")
    missing = []

    for folder in (source_dir, target_dir):
        if not folder.is_dir():
            missing.append(str(folder.relative_to(root)))
            continue
        for filename in required_files:
            if not (folder / filename).is_file():
                missing.append(str((folder / filename).relative_to(root)))

    return {
        "status": "PASS" if not missing else "FAIL",
        "connection": CONNECTION_NAME,
        "source": str(source_relative),
        "target": str(target_relative),
        "verified_files": list(required_files),
        "missing": missing,
    }


if __name__ == "__main__":
    result = check_connection()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["status"] == "PASS" else 1)
