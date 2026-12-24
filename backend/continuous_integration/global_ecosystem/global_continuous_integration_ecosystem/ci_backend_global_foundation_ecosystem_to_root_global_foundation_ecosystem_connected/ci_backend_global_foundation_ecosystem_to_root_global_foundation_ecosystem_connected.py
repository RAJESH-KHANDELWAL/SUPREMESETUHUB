"""Backend Global Foundation Ecosystem -> Root Global Foundation Ecosystem check."""
from pathlib import Path
import json
import sys

AREA = "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"
DIRECTION = "backend_to_root"


def repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (
            (parent / "foundation/global_ecosystem/global_foundation_ecosystem").is_dir()
            and (parent / "backend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir()
        ):
            return parent
    raise RuntimeError("Repository root containing both Global Foundation Ecosystems was not found")


def connect() -> dict:
    root = repository_root()
    checks = {
        "root_global_foundation_ecosystem": (root / "foundation/global_ecosystem/global_foundation_ecosystem").is_dir(),
        "backend_global_foundation_ecosystem": (root / "backend/foundation/global_ecosystem/global_foundation_ecosystem").is_dir(),
        "backend_manager_py": (root / "backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.py").is_file(),
        "backend_manager_php": (root / "backend/foundation/global_ecosystem/global_foundation_ecosystem/manager.php").is_file(),
        "root_area": (root / AREA).is_dir(),
        "backend_area": (root / "backend" / AREA).is_dir(),
    }
    return {"direction": DIRECTION, "area": AREA, "checks": checks, "connected": all(checks.values())}


if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
