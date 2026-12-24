"""Backend Infrastructure to Root connection check."""
from pathlib import Path
import json

NAME = "CI_BACKEND_INFRASTRUCTURE_TO_ROOT_INFRASTRUCTURE_CONNECTED"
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
        "root_infrastructure": (root / "infrastructure").is_dir(),
        "backend_infrastructure": (root / "backend/infrastructure").is_dir(),
        "root_infrastructure_manager_py": (root / "infrastructure/manager.py").is_file(),
        "root_infrastructure_manager_php": (root / "infrastructure/manager.php").is_file(),
        "backend_infrastructure_manager_py": (root / "backend/infrastructure/manager.py").is_file(),
        "backend_infrastructure_manager_php": (root / "backend/infrastructure/manager.php").is_file(),
        "backend_global_ci_area": (root / CI_AREA).is_dir(),
    }
    return {"name": NAME, "direction": DIRECTION, "area": CI_AREA, "checks": checks, "connected": all(checks.values())}


if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
