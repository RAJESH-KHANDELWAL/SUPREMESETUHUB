"""CI_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED CI connection validator."""
from pathlib import Path
import json

NAME = "CI_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED"
DIRECTION = "frontend_to_backend"
ECOSYSTEM = "infrastructure/global_ecosystem/global_infrastructure_ecosystem"
CI_AREA = "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"


def repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py").is_file() and (parent / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root containing both frontend and backend infrastructure managers was not found")


def connect() -> dict:
    root = repository_root()
    checks = {
        "frontend_infrastructure_ecosystem": (root / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir(),
        "backend_infrastructure_ecosystem": (root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir(),
        "frontend_manager_py": (root / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py").is_file(),
        "frontend_manager_php": (root / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php").is_file(),
        "backend_manager_py": (root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py").is_file(),
        "backend_manager_php": (root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php").is_file(),
        "backend_global_ci_area": (root / CI_AREA).is_dir(),
    }
    return {"name": NAME, "direction": DIRECTION, "ecosystem": ECOSYSTEM, "area": CI_AREA, "checks": checks, "connected": all(checks.values())}


if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
