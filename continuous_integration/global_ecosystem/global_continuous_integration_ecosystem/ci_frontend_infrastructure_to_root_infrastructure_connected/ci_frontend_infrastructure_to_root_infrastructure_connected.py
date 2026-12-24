"""Structural check for frontend Infrastructure to root Infrastructure."""
from pathlib import Path
import json

file = Path(__file__).resolve()
root = next((p for p in file.parents if (p / "infrastructure/manager.py").is_file() and (p / "backend/infrastructure/manager.py").is_file() and (p / "frontend/infrastructure/manager.py").is_file()), None)
checks = {"repository_root_found": root is not None}
if root:
    checks.update({
        "root_infrastructure_python": (root / "infrastructure/manager.py").is_file(),
        "root_infrastructure_php": (root / "infrastructure/manager.php").is_file(),
        "backend_infrastructure_python": (root / "backend/infrastructure/manager.py").is_file(),
        "backend_infrastructure_php": (root / "backend/infrastructure/manager.php").is_file(),
        "frontend_infrastructure_python": (root / "frontend/infrastructure/manager.py").is_file(),
        "frontend_infrastructure_php": (root / "frontend/infrastructure/manager.php").is_file(),
        "root_ci_area": (root / "continuous_integration").is_dir(),
        "backend_ci_area": (root / "backend/continuous_integration").is_dir(),
        "frontend_ci_area": (root / "frontend/continuous_integration").is_dir(),
    })
report = {"name": "CI_FRONTEND_INFRASTRUCTURE_TO_ROOT_INFRASTRUCTURE_CONNECTED", "direction": "frontend_to_root", "checks": checks, "connected": all(checks.values())}
print(json.dumps(report, indent=2))
raise SystemExit(0 if report["connected"] else 1)
