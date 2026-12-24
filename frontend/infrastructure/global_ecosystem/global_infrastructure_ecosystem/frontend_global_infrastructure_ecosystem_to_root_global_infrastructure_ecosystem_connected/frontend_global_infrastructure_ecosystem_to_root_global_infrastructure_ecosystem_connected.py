"""FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED structural connection check."""
from pathlib import Path
import json

AREA = "py"
NAME = "FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED"
DIRECTION = "frontend_to_root"

def repository_root():
    for parent in Path(__file__).resolve().parents:
        required = (
            parent / "infrastructure/global_ecosystem/global_infrastructure_ecosystem",
            parent / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem",
            parent / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem",
        )
        if all(path.is_dir() for path in required):
            return parent
    raise RuntimeError("Repository root containing Root, Backend and Frontend Global Infrastructure Ecosystems was not found")

def connect():
    root = repository_root()
    checks = {
        "frontend_global_infrastructure_ecosystem": (root / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir(),
        "root_global_infrastructure_ecosystem": (root / "infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir(),
        "frontend_global_infrastructure_manager_python": (root / "frontend/infrastructure/global_ecosystem/manager.py").is_file(),
        "frontend_global_infrastructure_manager_php": (root / "frontend/infrastructure/global_ecosystem/manager.php").is_file(),
        "root_global_infrastructure_manager_python": (root / "infrastructure/manager.py").is_file(),
        "root_global_infrastructure_manager_php": (root / "infrastructure/manager.php").is_file(),
    }
    return {"name": NAME, "area": AREA, "direction": DIRECTION, "checks": checks, "connected": all(checks.values())}

if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
