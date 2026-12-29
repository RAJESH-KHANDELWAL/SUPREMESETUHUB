"""Structural connection check; does not synchronize or execute workflows."""
from pathlib import Path

def find_repository_root() -> Path:
    for candidate in Path(__file__).resolve().parents:
        if (candidate / "backend").is_dir() and (candidate / "frontend").is_dir():
            return candidate
    raise RuntimeError("Repository root not found")

repository_root = find_repository_root

def check_connection() -> dict:
    root = find_repository_root()
    source = root / "backend/workflow/global_ecosystem/global_workflow_ecosystem"
    target = root / "frontend/workflow/global_ecosystem/global_workflow_ecosystem"
    missing = [str(path.relative_to(root)) for path in (source, target) if not path.is_dir()]
    return {"status": "PASS" if not missing else "FAIL", "source": str(source.relative_to(root)), "target": str(target.relative_to(root)), "missing": missing}

def main() -> int:
    result = check_connection()
    print(result)
    return 0 if result["status"] == "PASS" else 1

if __name__ == "__main__":
    raise SystemExit(main())
