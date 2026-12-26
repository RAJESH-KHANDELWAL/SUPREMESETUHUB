"""FRONTEND_INFRASTRUCTURE_TO_BACKEND_INFRASTRUCTURE_CONNECTED direct Infrastructure structure check."""
from pathlib import Path
import json
NAME = "FRONTEND_INFRASTRUCTURE_TO_BACKEND_INFRASTRUCTURE_CONNECTED"
DIRECTION = "frontend_to_backend"
def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "infrastructure/manager.py").is_file(): return parent
    raise RuntimeError("Repository root with Infrastructure manager was not found")
def connect():
    root = repository_root()
    layers = {"root": root/"infrastructure", "backend": root/"backend/infrastructure", "frontend": root/"frontend/infrastructure"}
    checks = {}
    for layer in ("frontend", "backend"):
        base = layers[layer]
        checks[f"{layer}_infrastructure_directory"] = base.is_dir()
        checks[f"{layer}_infrastructure_manager_python"] = (base/"manager.py").is_file()
        checks[f"{layer}_infrastructure_manager_php"] = (base/"manager.php").is_file()
        category = root if layer == "root" else root/layer
        checks[f"{layer}_python_category"] = (category/"py").is_dir()
        checks[f"{layer}_php_category"] = (category/"php").is_dir()
    return {"name": NAME, "direction": DIRECTION, "checks": checks, "connected": all(checks.values())}
if __name__ == "__main__":
    report=connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
