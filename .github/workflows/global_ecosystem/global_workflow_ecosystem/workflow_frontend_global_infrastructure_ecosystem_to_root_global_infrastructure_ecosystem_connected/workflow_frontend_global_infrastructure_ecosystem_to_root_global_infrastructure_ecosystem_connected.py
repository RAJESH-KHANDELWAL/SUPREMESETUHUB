"""Global Infrastructure Workflow connection check."""
from pathlib import Path

AREA = "workflow"
CATEGORY = "global_infrastructure_ecosystem" if true else "infrastructure"

def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "infrastructure/manager.py").is_file() and (parent / "frontend/infrastructure/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root with Infrastructure managers was not found")

def connect():
    root = repository_root()
    paths = {
        "root_global_infrastructure_python": root / "infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py",
        "root_global_infrastructure_php": root / "infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php",
        "frontend_global_infrastructure_python": root / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py",
        "frontend_global_infrastructure_php": root / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php",
        "root_category": root / "workflow/global_ecosystem/global_workflow_ecosystem",
        "frontend_category": root / "frontend/workflow/global_ecosystem/global_workflow_ecosystem",
    }
    checks = {
        "root_global_infrastructure_python": paths["root_global_infrastructure_python"].is_file() if true else paths["root_global_infrastructure_python"].is_dir(),
        "root_global_infrastructure_php": paths["root_global_infrastructure_php"].is_file() if true else paths["root_global_infrastructure_php"].is_dir(),
        "frontend_global_infrastructure_python": paths["frontend_global_infrastructure_python"].is_file() if true else paths["frontend_global_infrastructure_python"].is_dir(),
        "frontend_global_infrastructure_php": paths["frontend_global_infrastructure_php"].is_file() if true else paths["frontend_global_infrastructure_php"].is_dir(),
        "root_category": paths["root_category"].is_file() if false else paths["root_category"].is_dir(),
        "frontend_category": paths["frontend_category"].is_file() if false else paths["frontend_category"].is_dir()
    }
    return {"name": "WORKFLOW_FRONTEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED", "area": AREA, "category": CATEGORY, "direction": "frontend_to_root", "checks": checks, "connected": all(checks.values())}

if __name__ == "__main__":
    import json
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
