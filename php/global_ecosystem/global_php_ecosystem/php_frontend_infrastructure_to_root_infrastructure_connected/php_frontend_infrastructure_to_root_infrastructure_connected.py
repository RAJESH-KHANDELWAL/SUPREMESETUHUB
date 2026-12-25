"""FRONTEND_INFRASTRUCTURE_TO_ROOT_INFRASTRUCTURE_CONNECTED structural connection check (php)."""
from pathlib import Path
import json
AREA = "php"
NAME = "FRONTEND_INFRASTRUCTURE_TO_ROOT_INFRASTRUCTURE_CONNECTED"
DIRECTION = "frontend_to_root"
def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "infrastructure/manager.py").is_file() and (parent / "frontend/infrastructure/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root with Root and Frontend Infrastructure managers was not found")
def connect():
    root = repository_root()
    checks = {
        "root_infrastructure_manager_python": (root / "infrastructure/manager.py").is_file(),
        "root_infrastructure_manager_php": (root / "infrastructure/manager.php").is_file(),
        "frontend_infrastructure_manager_python": (root / "frontend/infrastructure/manager.py").is_file(),
        "frontend_infrastructure_manager_php": (root / "frontend/infrastructure/manager.php").is_file(),
        "root_layer_directory": (root / "php").is_dir(),
        "frontend_layer_directory": (root / "frontend/php").is_dir(),
    }
    return {"name": NAME, "area": AREA, "direction": DIRECTION, "checks": checks, "connected": all(checks.values())}
if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
