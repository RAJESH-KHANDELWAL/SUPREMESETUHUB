"""Root Infrastructure to Backend Infrastructure connection check (php)."""
from pathlib import Path

AREA = "php"
CATEGORY = "php"
def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "infrastructure/manager.py").is_file() and (parent / "backend/infrastructure/manager.py").is_file(): return parent
    raise RuntimeError("Repository root with both Infrastructure managers was not found")
def connect():
    root = repository_root()
    paths = {
    "root_infrastructure_python": root / "infrastructure" / "manager.py",
    "root_infrastructure_php": root / "infrastructure" / "manager.php",
    "backend_infrastructure_python": root / "backend" / "infrastructure" / "manager.py",
    "backend_infrastructure_php": root / "backend" / "infrastructure" / "manager.php",
    "root_category": root / "php",
    "backend_category": root / "backend/php",
    }
    checks = {name: path.is_file() if name.endswith(("python", "php")) else path.is_dir() for name, path in paths.items()}
    return {"name":"ROOT_INFRASTRUCTURE_TO_BACKEND_INFRASTRUCTURE","area":AREA,"category":CATEGORY,"direction":"root_to_backend","checks":checks,"connected":all(checks.values())}
if __name__ == "__main__":
    import json
    report=connect(); print(json.dumps(report,indent=2)); raise SystemExit(0 if report["connected"] else 1)
