"""backend_infrastructure_to_frontend_infrastructure_connected structural connection check; filesystem contract only, not a runtime bridge."""
from pathlib import Path
import json

NAME = "BACKEND_INFRASTRUCTURE_TO_FRONTEND_INFRASTRUCTURE_CONNECTED"
DIRECTION = "backend_to_frontend"

def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "foundation/manager.py").is_file() and (parent / "backend/foundation/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root was not found")

def connect():
    root = repository_root()
    checks = {
        ("source_manager_python", root / "backend/infrastructure/manager.py"),
        ("source_manager_php", root / "backend/infrastructure/manager.php"),
        ("target_manager_python", root / "frontend/infrastructure/manager.py"),
        ("target_manager_php", root / "frontend/infrastructure/manager.php"),
        ("source_python_area", root / "backend/py"),
        ("source_php_area", root / "backend/php"),
        ("target_python_area", root / "frontend/py"),
        ("target_php_area", root / "frontend/php")
    }
    results = {name: (path.is_dir() if name.endswith(("area","ecosystem")) else path.is_file()) for name, path in checks.items()}
    return {"name": NAME, "direction": DIRECTION, "checks": results, "connected": all(results.values()), "connection_type": "filesystem structure check; not a runtime bridge"}

if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
