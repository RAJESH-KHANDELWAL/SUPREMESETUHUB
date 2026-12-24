"""Backend Global Infrastructure Ecosystem to Root connection check."""
from pathlib import Path
import json

NAME = "CI_BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED"
DIRECTION = "backend_to_root"
CI_AREA = "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"


def repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "infrastructure/manager.py").is_file() and (parent / "backend/infrastructure/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root containing Root and Backend Infrastructure managers was not found")


def connect() -> dict:
    root = repository_root()
    checks = {
        "root_global_infrastructure_ecosystem": (root / "infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir(),
        "backend_global_infrastructure_ecosystem": (root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem").is_dir(),
        "root_global_infrastructure_manager_py": (root / "infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py").is_file(),
        "root_global_infrastructure_manager_php": (root / "infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php").is_file(),
        "backend_global_infrastructure_manager_py": (root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py").is_file(),
        "backend_global_infrastructure_manager_php": (root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php").is_file(),
        "backend_global_ci_area": (root / CI_AREA).is_dir(),
    }
    return {"name": NAME, "direction": DIRECTION, "area": CI_AREA, "checks": checks, "connected": all(checks.values())}


if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
