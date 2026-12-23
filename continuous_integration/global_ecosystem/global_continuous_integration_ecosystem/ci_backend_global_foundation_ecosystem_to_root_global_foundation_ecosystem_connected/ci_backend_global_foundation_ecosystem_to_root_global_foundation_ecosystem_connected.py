"""BACKEND GLOBAL FOUNDATION ECOSYSTEM TO ROOT GLOBAL FOUNDATION ECOSYSTEM connection check (continuous_integration)."""
from pathlib import Path
import json

AREA = "continuous_integration"
DIRECTION = "backend_to_root"
NAME = "BACKEND_GLOBAL_FOUNDATION_ECOSYSTEM_TO_ROOT_GLOBAL_FOUNDATION_ECOSYSTEM"

def repository_root():
    for parent in Path(__file__).resolve().parents:
        root_ecosystem = parent / "foundation/global_ecosystem/global_foundation_ecosystem"
        backend_ecosystem = parent / "backend/foundation/global_ecosystem/global_foundation_ecosystem"
        if root_ecosystem.is_dir() and backend_ecosystem.is_dir():
            return parent
    raise RuntimeError("Repository root containing both Global Foundation Ecosystems was not found")

def connect():
    root = repository_root()
    checks = {
        "root_global_foundation_ecosystem": (root / "foundation/global_ecosystem/global_foundation_ecosystem").is_dir(),
        "backend_global_foundation_ecosystem": (root / "backend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir(),
        "backend_global_foundation_manager_python": (root / "backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py").is_file(),
        "backend_global_foundation_manager_php": (root / "backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php").is_file(),
        "root_area": (root / "continuous_integration").is_dir(),
        "backend_area": (root / "backend" / "continuous_integration").is_dir(),
    }
    return {"name": NAME, "area": AREA, "direction": DIRECTION, "checks": checks, "connected": all(checks.values())}

if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
