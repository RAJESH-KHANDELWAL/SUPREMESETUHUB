"""WORKFLOW global connection check: backend/workflow/global_ecosystem/global_workflow_ecosystem -> frontend/workflow/global_ecosystem/global_workflow_ecosystem."""
from pathlib import Path

def repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "backend").is_dir() and (parent / "frontend").is_dir():
            return parent
    raise RuntimeError("Repository root not found")

def check_connection() -> dict:
    root = repository_root()
    source = root / "backend/workflow/global_ecosystem/global_workflow_ecosystem"
    target = root / "frontend/workflow/global_ecosystem/global_workflow_ecosystem"
    missing = [str(path.relative_to(root)) for path in (source, target) if not path.is_dir()]
    return {"status": "PASS" if not missing else "FAIL", "source": "backend/workflow/global_ecosystem/global_workflow_ecosystem", "target": "frontend/workflow/global_ecosystem/global_workflow_ecosystem", "missing": missing}

if __name__ == "__main__":
    result = check_connection()
    print(result)
    raise SystemExit(0 if result["status"] == "PASS" else 1)
