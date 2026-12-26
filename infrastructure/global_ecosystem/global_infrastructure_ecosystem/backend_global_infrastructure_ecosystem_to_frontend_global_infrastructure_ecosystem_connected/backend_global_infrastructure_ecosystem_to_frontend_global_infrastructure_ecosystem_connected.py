"""backend_global_infrastructure_ecosystem_to_frontend_global_infrastructure_ecosystem_connected structural connection check; filesystem contract only, not a runtime bridge."""
from pathlib import Path
import json

NAME = "BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED"
DIRECTION = "backend_to_frontend"

def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "foundation/manager.py").is_file() and (parent / "backend/foundation/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root was not found")

def connect():
    root = repository_root()
    checks = {
        ("source_ecosystem", root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem"),
        ("target_ecosystem", root / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem"),
        ("source_manager_python", root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py"),
        ("source_manager_php", root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php")
    }
    results = {name: (path.is_dir() if name.endswith(("area","ecosystem")) else path.is_file()) for name, path in checks.items()}
    return {"name": NAME, "direction": DIRECTION, "checks": results, "connected": all(results.values()), "connection_type": "filesystem structure check; not a runtime bridge"}

if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
