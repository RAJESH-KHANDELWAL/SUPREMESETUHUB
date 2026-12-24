"""CI_BACKEND_GLOBAL_FOUNDATION_ECOSYSTEM_TO_FRONTEND_GLOBAL_FOUNDATION_ECOSYSTEM_CONNECTED CI connection validator."""
from pathlib import Path
import json

NAME = "CI_BACKEND_GLOBAL_FOUNDATION_ECOSYSTEM_TO_FRONTEND_GLOBAL_FOUNDATION_ECOSYSTEM_CONNECTED"
DIRECTION = "backend_to_frontend"
ECOSYSTEM = "foundation/global_ecosystem/global_foundation_ecosystem"
CI_AREA = "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"


def repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py").is_file() and (parent / "frontend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root containing both backend and frontend foundation managers was not found")


def connect() -> dict:
    root = repository_root()
    checks = {
        "backend_foundation_ecosystem": (root / "backend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir(),
        "frontend_foundation_ecosystem": (root / "frontend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir(),
        "backend_manager_py": (root / "backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py").is_file(),
        "backend_manager_php": (root / "backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php").is_file(),
        "frontend_manager_py": (root / "frontend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py").is_file(),
        "frontend_manager_php": (root / "frontend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php").is_file(),
        "backend_global_ci_area": (root / CI_AREA).is_dir(),
    }
    return {"name": NAME, "direction": DIRECTION, "ecosystem": ECOSYSTEM, "area": CI_AREA, "checks": checks, "connected": all(checks.values())}


if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
