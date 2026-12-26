"""Root Infrastructure to Backend Infrastructure connection check."""
from pathlib import Path
import json

AREA = "workflow"
CATEGORY = "infrastructure"
DIRECTION = "root_to_backend"
NAME = "WORKFLOW_ROOT_INFRASTRUCTURE_TO_BACKEND_INFRASTRUCTURE_CONNECTED"


def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "infrastructure/manager.py").is_file() and (parent / "backend/infrastructure/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root with Root and Backend Infrastructure managers was not found")


def connect():
    root = repository_root()
    paths = {
        "root_infrastructure_python": root / "infrastructure/manager.py",
        "root_infrastructure_php": root / "infrastructure/manager.php",
        "backend_infrastructure_python": root / "backend/infrastructure/manager.py",
        "backend_infrastructure_php": root / "backend/infrastructure/manager.php",
        "root_category": root / "workflow",
        "backend_category": root / "backend/workflow",
    }
    checks = {
        "root_infrastructure_python": paths["root_infrastructure_python"].is_file(),
        "root_infrastructure_php": paths["root_infrastructure_php"].is_file(),
        "backend_infrastructure_python": paths["backend_infrastructure_python"].is_file(),
        "backend_infrastructure_php": paths["backend_infrastructure_php"].is_file(),
        "root_category": paths["root_category"].is_dir(),
        "backend_category": paths["backend_category"].is_dir(),
    }
    return {
        "name": NAME,
        "area": AREA,
        "category": CATEGORY,
        "direction": DIRECTION,
        "checks": checks,
        "connected": all(checks.values()),
    }


if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
