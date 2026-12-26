"""Frontend Foundation to Backend Foundation connection check (py)."""
from pathlib import Path
import json

AREA = "py"
NAME = "FRONTEND_FOUNDATION_TO_BACKEND_FOUNDATION_CONNECTED"
DIRECTION = "frontend_to_backend"


def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "foundation/manager.py").is_file() and (parent / "frontend/foundation/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root with Root and Frontend Foundation managers was not found")


def connect():
    root = repository_root()
    checks = {
        "root_foundation_manager_python": (root / "foundation/manager.py").is_file(),
        "root_foundation_manager_php": (root / "foundation/manager.php").is_file(),
        "backend_foundation_manager_python": (root / "backend/foundation/manager.py").is_file(),
        "backend_foundation_manager_php": (root / "backend/foundation/manager.php").is_file(),
        "frontend_foundation_manager_python": (root / "frontend/foundation/manager.py").is_file(),
        "frontend_foundation_manager_php": (root / "frontend/foundation/manager.php").is_file(),
        "root_python_category": (root / "py").is_dir(),
        "root_php_category": (root / "php").is_dir(),
        "backend_python_category": (root / "backend/py").is_dir(),
        "backend_php_category": (root / "backend/php").is_dir(),
        "frontend_python_category": (root / "frontend/py").is_dir(),
        "frontend_php_category": (root / "frontend/php").is_dir(),
    }
    return {"name": NAME, "area": AREA, "direction": DIRECTION, "checks": checks, "connected": all(checks.values())}


if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
