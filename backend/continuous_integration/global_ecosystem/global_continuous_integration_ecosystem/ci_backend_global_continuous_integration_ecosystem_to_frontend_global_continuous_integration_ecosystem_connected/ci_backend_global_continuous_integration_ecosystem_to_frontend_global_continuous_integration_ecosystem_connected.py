"""CI global connection check: backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem -> frontend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem."""
from pathlib import Path

def repository_root() -> Path:
    for parent in Path(__file__).resolve().parents:
        if (parent / "backend").is_dir() and (parent / "frontend").is_dir():
            return parent
    raise RuntimeError("Repository root not found")

def check_connection() -> dict:
    root = repository_root()
    source = root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"
    target = root / "frontend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"
    missing = [str(path.relative_to(root)) for path in (source, target) if not path.is_dir()]
    return {"status": "PASS" if not missing else "FAIL", "source": "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem", "target": "frontend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem", "missing": missing}

if __name__ == "__main__":
    result = check_connection()
    print(result)
    raise SystemExit(0 if result["status"] == "PASS" else 1)
