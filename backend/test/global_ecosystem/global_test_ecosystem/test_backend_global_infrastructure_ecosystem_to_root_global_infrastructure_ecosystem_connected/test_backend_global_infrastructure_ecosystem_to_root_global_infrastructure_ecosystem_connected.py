"""test_backend_global_infrastructure_ecosystem_to_root_global_infrastructure_ecosystem_connected structural Infrastructure test."""
from pathlib import Path
import json
AREA = "backend"
NAME = "TEST_BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED"
DIRECTION = "backend_to_root"
def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "infrastructure/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root with Infrastructure manager was not found")
def connect():
    root = repository_root()
    checks = {
        "root_infrastructure_manager_python": (root / "infrastructure/manager.py").is_file(),
        "root_infrastructure_manager_php": (root / "infrastructure/manager.php").is_file(),
        "root_test_directory": (root / "test").is_dir(),
        "backend_infrastructure_manager_python": (root / "backend/infrastructure/manager.py").is_file(),
        "backend_infrastructure_manager_php": (root / "backend/infrastructure/manager.php").is_file(),
        "backend_test_directory": (root / "backend/test").is_dir(),
    }
    return {"name": NAME, "area": AREA, "direction": DIRECTION, "checks": checks, "connected": all(checks.values())}
if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
