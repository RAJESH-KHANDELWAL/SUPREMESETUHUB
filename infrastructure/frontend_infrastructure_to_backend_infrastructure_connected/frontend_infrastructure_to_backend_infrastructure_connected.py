"""FRONTEND_INFRASTRUCTURE_TO_BACKEND_INFRASTRUCTURE_CONNECTED direct Infrastructure connection check (py)."""
from pathlib import Path
import json

NAME = "FRONTEND_INFRASTRUCTURE_TO_BACKEND_INFRASTRUCTURE_CONNECTED"
DIRECTION = "frontend_to_backend"

def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "infrastructure/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root with Infrastructure manager was not found")

def connect():
    root = repository_root()
    checks = {
        "root_infrastructure_manager_python": (root / "infrastructure/manager.py").is_file(),
        "root_infrastructure_manager_php": (root / "infrastructure/manager.php").is_file(),
        "backend_infrastructure_manager_python": (root / "backend/infrastructure/manager.py").is_file(),
        "backend_infrastructure_manager_php": (root / "backend/infrastructure/manager.php").is_file(),
        "frontend_infrastructure_manager_python": (root / "frontend/infrastructure/manager.py").is_file(),
        "frontend_infrastructure_manager_php": (root / "frontend/infrastructure/manager.php").is_file(),
        "root_area": (root / "py").is_dir(),
        "backend_area": (root / "backend/py").is_dir(),
        "frontend_area": (root / "frontend/py").is_dir(),
    }
    if DIRECTION in ("backend_to_root", "root_to_backend"):
        selected = ("root_infrastructure_manager_python", "root_infrastructure_manager_php", "backend_infrastructure_manager_python", "backend_infrastructure_manager_php", "root_area", "backend_area")
    elif DIRECTION in ("frontend_to_root", "root_to_frontend"):
        selected = ("root_infrastructure_manager_python", "root_infrastructure_manager_php", "frontend_infrastructure_manager_python", "frontend_infrastructure_manager_php", "root_area", "frontend_area")
    else:
        selected = ("backend_infrastructure_manager_python", "backend_infrastructure_manager_php", "frontend_infrastructure_manager_python", "frontend_infrastructure_manager_php", "backend_area", "frontend_area")
    selected_checks = {key: checks[key] for key in selected}
    return {"name": NAME, "area": "py", "direction": DIRECTION, "checks": selected_checks, "connected": all(selected_checks.values())}

if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
