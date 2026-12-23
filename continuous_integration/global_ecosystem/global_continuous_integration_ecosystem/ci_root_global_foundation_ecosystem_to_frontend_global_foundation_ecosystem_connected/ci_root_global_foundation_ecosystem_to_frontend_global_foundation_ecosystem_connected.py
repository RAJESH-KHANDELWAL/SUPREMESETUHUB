"""ROOT_GLOBAL_FOUNDATION_ECOSYSTEM_TO_FRONTEND_GLOBAL_FOUNDATION_ECOSYSTEM_CONNECTED structural Global Foundation Ecosystem connection check (continuous_integration)."""
from pathlib import Path
import json

AREA = "continuous_integration"
NAME = "ROOT_GLOBAL_FOUNDATION_ECOSYSTEM_TO_FRONTEND_GLOBAL_FOUNDATION_ECOSYSTEM_CONNECTED"
DIRECTION = "root_to_frontend"

def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "foundation/manager.py").is_file() and (parent / "frontend/foundation/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root with Root and Frontend Foundation managers was not found")

def connect():
    root = repository_root()
    checks = {
        "root_global_foundation_ecosystem": (root / "foundation/global_ecosystem/global_foundation_ecosystem").is_dir(),
        "frontend_global_foundation_ecosystem": (root / "frontend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir(),
        "frontend_global_foundation_manager_python": (root / "frontend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py").is_file(),
        "frontend_global_foundation_manager_php": (root / "frontend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php").is_file(),
        "root_area": (root / "continuous_integration").is_dir(),
        "frontend_area": (root / "frontend/continuous_integration").is_dir(),
    }
    return {"name": NAME, "area": AREA, "direction": DIRECTION, "checks": checks, "connected": all(checks.values())}

if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
