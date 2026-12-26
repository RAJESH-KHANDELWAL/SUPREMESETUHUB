"""Frontend Foundation to Backend Foundation connection check (py)."""
from pathlib import Path
import json

AREA = "py"
NAME = "FRONTEND_FOUNDATION_TO_BACKEND_FOUNDATION_CONNECTED"
DIRECTION = "frontend_to_backend"

def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "backend/foundation/manager.py").is_file() and (parent / "frontend/foundation/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root with Backend and Frontend Foundation managers was not found")

def connect():
    root = repository_root()
    checks = {
        "frontend_foundation_manager_python": (root / "frontend/foundation/manager.py").is_file(),
        "frontend_foundation_manager_php": (root / "frontend/foundation/manager.php").is_file(),
        "backend_foundation_manager_python": (root / "backend/foundation/manager.py").is_file(),
        "backend_foundation_manager_php": (root / "backend/foundation/manager.php").is_file(),
        "frontend_py_category": (root / "frontend/py").is_dir(),
        "backend_py_category": (root / "backend/py").is_dir(),
    }
    return {"name": NAME, "area": AREA, "direction": DIRECTION, "checks": checks, "connected": all(checks.values())}

if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
