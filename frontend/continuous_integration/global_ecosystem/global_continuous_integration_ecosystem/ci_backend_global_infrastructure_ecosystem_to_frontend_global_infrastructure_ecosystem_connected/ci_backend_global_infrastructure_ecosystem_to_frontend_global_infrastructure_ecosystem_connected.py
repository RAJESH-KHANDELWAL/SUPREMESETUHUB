"""ci_backend_global_infrastructure_ecosystem_to_frontend_global_infrastructure_ecosystem_connected CI connection validator."""
from pathlib import Path
import json

NAME = "CI_BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED"
DIRECTION = "backend_to_frontend"
ECOSYSTEM = "infrastructure/global_ecosystem/global_infrastructure_ecosystem"
CI_AREA = "frontend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"


def repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "foundation/global_ecosystem/global_foundation_ecosystem").is_dir() and (parent / "frontend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir():
            return parent
    raise RuntimeError("Repository root for infrastructure connection was not found")


def connect() -> dict:
    root = repository_root()
    checks = {
        "backend_infrastructure_ecosystem": (root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir(),
        "frontend_infrastructure_ecosystem": (root / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir(),
        "backend_manager_py": (root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py").is_file(),
        "backend_manager_php": (root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php").is_file(),
        "frontend_manager_py": (root / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py").is_file(),
        "frontend_manager_php": (root / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php").is_file(),
        "frontend_global_ci_area": (root / "frontend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem").is_dir()
    }
    return {"name": NAME, "direction": DIRECTION, "ecosystem": ECOSYSTEM, "area": CI_AREA, "checks": checks, "connected": all(checks.values())}


if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
