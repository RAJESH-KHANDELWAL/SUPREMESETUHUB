"""BACKEND GLOBAL FOUNDATION ECOSYSTEM TO FRONTEND GLOBAL FOUNDATION ECOSYSTEM check (py)."""
from pathlib import Path
import json

AREA = "py"
NAME = "BACKEND_GLOBAL_FOUNDATION_ECOSYSTEM_TO_FRONTEND_GLOBAL_FOUNDATION_ECOSYSTEM_CONNECTED"
DIRECTION = "backend_to_frontend"

def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "backend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir() and (parent / "frontend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir():
            return parent
    raise RuntimeError("Repository root containing Backend and Frontend Global Foundation Ecosystems was not found")

def connect():
    root = repository_root()
    backend = root / "backend/foundation/global_ecosystem/global_foundation_ecosystem"
    frontend = root / "frontend/foundation/global_ecosystem/global_foundation_ecosystem"
    checks = {
        "backend_global_foundation_ecosystem": backend.is_dir(),
        "frontend_global_foundation_ecosystem": frontend.is_dir(),
        "backend_global_foundation_manager_python": (backend / "manager.py").is_file(),
        "backend_global_foundation_manager_php": (backend / "manager.php").is_file(),
        "frontend_global_foundation_manager_python": (frontend / "manager.py").is_file(),
        "frontend_global_foundation_manager_php": (frontend / "manager.php").is_file(),
        "backend_py_category": (root / "backend/py").is_dir(),
        "frontend_py_category": (root / "frontend/py").is_dir(),
    }
    return {"name": NAME, "area": AREA, "direction": DIRECTION, "checks": checks, "connected": all(checks.values())}

if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
