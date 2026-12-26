"""FRONTEND GLOBAL FOUNDATION ECOSYSTEM TO BACKEND GLOBAL FOUNDATION ECOSYSTEM connection check (py)."""
from pathlib import Path
import json

AREA = "py"
NAME = "FRONTEND_GLOBAL_FOUNDATION_ECOSYSTEM_TO_BACKEND_GLOBAL_FOUNDATION_ECOSYSTEM_CONNECTED"
DIRECTION = "frontend_to_backend"


def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (
            (parent / "frontend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir()
            and (parent / "backend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir()
        ):
            return parent
    raise RuntimeError("Repository root containing Frontend and Backend Global Foundation Ecosystems was not found")


def connect():
    root = repository_root()
    frontend = root / "frontend/foundation/global_ecosystem/global_foundation_ecosystem"
    backend = root / "backend/foundation/global_ecosystem/global_foundation_ecosystem"
    checks = {
        "frontend_global_foundation_ecosystem": frontend.is_dir(),
        "backend_global_foundation_ecosystem": backend.is_dir(),
        "frontend_global_foundation_manager_python": (frontend / "manager.py").is_file(),
        "frontend_global_foundation_manager_php": (frontend / "manager.php").is_file(),
        "backend_global_foundation_manager_python": (backend / "manager.py").is_file(),
        "backend_global_foundation_manager_php": (backend / "manager.php").is_file(),
        "frontend_py_category": (root / "frontend/py").is_dir(),
        "backend_py_category": (root / "backend/py").is_dir(),
    }
    return {"name": NAME, "area": AREA, "direction": DIRECTION, "checks": checks, "connected": all(checks.values())}


if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
