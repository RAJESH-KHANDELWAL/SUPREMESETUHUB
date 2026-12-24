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
        "frontend_infrastructure_python": root / "frontend" / "infrastructure" / "manager.py",
        "frontend_infrastructure_php": root / "frontend" / "infrastructure" / "manager.php",
        "root_category": root / "workflow",
        "frontend_category": root / "frontend/workflow",
    }
    checks = {
        "root_infrastructure_python": paths["root_infrastructure_python"].is_file() if true else paths["root_infrastructure_python"].is_dir(),
        "root_infrastructure_php": paths["root_infrastructure_php"].is_file() if true else paths["root_infrastructure_php"].is_dir(),
        "frontend_infrastructure_python": paths["frontend_infrastructure_python"].is_file() if true else paths["frontend_infrastructure_python"].is_dir(),
        "frontend_infrastructure_php": paths["frontend_infrastructure_php"].is_file() if true else paths["frontend_infrastructure_php"].is_dir(),
        "root_category": paths["root_category"].is_file() if false else paths["root_category"].is_dir(),
        "frontend_category": paths["frontend_category"].is_file() if false else paths["frontend_category"].is_dir()
    }
    return {"name": "WORKFLOW_ROOT_INFRASTRUCTURE_TO_FRONTEND_INFRASTRUCTURE_CONNECTED", "area": AREA, "category": CATEGORY, "direction": "root_to_frontend", "checks": checks, "connected": all(checks.values())}

if __name__ == "__main__":
    import json
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
