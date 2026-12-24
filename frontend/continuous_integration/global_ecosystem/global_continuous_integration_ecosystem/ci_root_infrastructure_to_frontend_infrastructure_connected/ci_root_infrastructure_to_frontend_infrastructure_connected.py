"""ci_root_infrastructure_to_frontend_infrastructure_connected CI connection validator."""
from pathlib import Path
import json

NAME = "CI_ROOT_INFRASTRUCTURE_TO_FRONTEND_INFRASTRUCTURE_CONNECTED"
DIRECTION = "root_to_frontend"
ECOSYSTEM = "infrastructure"
CI_AREA = "frontend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"


def repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "foundation").is_dir() and (parent / "frontend").is_dir():
            return parent
    raise RuntimeError("Repository root for infrastructure connection was not found")


def connect() -> dict:
    root = repository_root()
    checks = {
        "root_infrastructure_ecosystem": (root / "infrastructure").is_dir(),
        "frontend_infrastructure_ecosystem": (root / "frontend/infrastructure").is_dir(),
        "frontend_manager_py": (root / "frontend/infrastructure/manager.py").is_file(),
        "frontend_manager_php": (root / "frontend/infrastructure/manager.php").is_file(),
        "frontend_global_ci_area": (root / "frontend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem").is_dir()
    }
    return {"name": NAME, "direction": DIRECTION, "ecosystem": ECOSYSTEM, "area": CI_AREA, "checks": checks, "connected": all(checks.values())}


if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
