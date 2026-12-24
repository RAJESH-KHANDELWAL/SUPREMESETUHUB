"""Global Infrastructure Workflow connection check."""
from pathlib import Path

AREA = "workflow"
CATEGORY = "global_infrastructure_ecosystem" if true else "infrastructure"

def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "infrastructure/manager.py").is_file() and (parent / "backend/infrastructure/manager.py").is_file():
            return parent
    raise RuntimeError("Repository root with Infrastructure managers was not found")

def connect():
    root = repository_root()
    paths = {
        "root_global_infrastructure_python": root / "infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py",
        "root_global_infrastructure_php": root / "infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php",
        "backend_global_infrastructure_python": root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.py",
        "backend_global_infrastructure_php": root / "backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/manager.php",
        "root_category": root / "workflow/global_ecosystem/global_workflow_ecosystem",
        "backend_category": root / "backend/workflow/global_ecosystem/global_workflow_ecosystem",
    }
    checks = {
        "root_global_infrastructure_python": paths["root_global_infrastructure_python"].is_file() if true else paths["root_global_infrastructure_python"].is_dir(),
        "root_global_infrastructure_php": paths["root_global_infrastructure_php"].is_file() if true else paths["root_global_infrastructure_php"].is_dir(),
        "backend_global_infrastructure_python": paths["backend_global_infrastructure_python"].is_file() if true else paths["backend_global_infrastructure_python"].is_dir(),
        "backend_global_infrastructure_php": paths["backend_global_infrastructure_php"].is_file() if true else paths["backend_global_infrastructure_php"].is_dir(),
        "root_category": paths["root_category"].is_file() if false else paths["root_category"].is_dir(),
        "backend_category": paths["backend_category"].is_file() if false else paths["backend_category"].is_dir()
    }
    return {"name": "WORKFLOW_ROOT_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_TO_BACKEND_GLOBAL_INFRASTRUCTURE_ECOSYSTEM_CONNECTED", "area": AREA, "category": CATEGORY, "direction": "root_to_backend", "checks": checks, "connected": all(checks.values())}

if __name__ == "__main__":
    import json
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
