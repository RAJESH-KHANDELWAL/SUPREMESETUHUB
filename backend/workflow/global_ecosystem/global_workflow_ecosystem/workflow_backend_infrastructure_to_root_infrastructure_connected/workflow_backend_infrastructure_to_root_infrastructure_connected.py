"""Infrastructure Workflow connection check."""
from pathlib import Path

AREA = "workflow"
CATEGORY = "global_infrastructure_ecosystem" if false else "infrastructure"

def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "infrastructure/manager.py").is_file() and (parent / "backend/infrastructure/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root with Infrastructure managers was not found")

def connect():
    root = repository_root()
    paths = {
        "root_infrastructure_python": root / "infrastructure" / "manager.py",
        "root_infrastructure_php": root / "infrastructure" / "manager.php",
        "backend_infrastructure_python": root / "backend" / "infrastructure" / "manager.py",
        "backend_infrastructure_php": root / "backend" / "infrastructure" / "manager.php",
        "root_category": root / "workflow",
        "backend_category": root / "backend/workflow",
    }
    checks = {
        "root_infrastructure_python": paths["root_infrastructure_python"].is_file() if true else paths["root_infrastructure_python"].is_dir(),
        "root_infrastructure_php": paths["root_infrastructure_php"].is_file() if true else paths["root_infrastructure_php"].is_dir(),
        "backend_infrastructure_python": paths["backend_infrastructure_python"].is_file() if true else paths["backend_infrastructure_python"].is_dir(),
        "backend_infrastructure_php": paths["backend_infrastructure_php"].is_file() if true else paths["backend_infrastructure_php"].is_dir(),
        "root_category": paths["root_category"].is_file() if false else paths["root_category"].is_dir(),
        "backend_category": paths["backend_category"].is_file() if false else paths["backend_category"].is_dir()
    }
    return {"name": "WORKFLOW_BACKEND_INFRASTRUCTURE_TO_ROOT_INFRASTRUCTURE_CONNECTED", "area": AREA, "category": CATEGORY, "direction": "backend_to_root", "checks": checks, "connected": all(checks.values())}

if __name__ == "__main__":
    import json
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
