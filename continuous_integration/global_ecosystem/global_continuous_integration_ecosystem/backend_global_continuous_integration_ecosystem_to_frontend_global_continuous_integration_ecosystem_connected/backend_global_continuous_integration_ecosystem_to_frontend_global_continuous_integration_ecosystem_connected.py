"""Check the backend to frontend global CI ecosystem directory connection."""
from pathlib import Path


def check_connection():
    current = Path(__file__).resolve()
    root = next((p for p in current.parents if (p / "continuous_integration").is_dir() and (p / "backend").is_dir() and (p / "frontend").is_dir()), None)
    if root is None:
        return {"status": "FAIL", "reason": "Repository root not found"}
    source = root / "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"
    target = root / "frontend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem"
    missing = [str(p.relative_to(root)) for p in (source, target) if not p.is_dir()]
    return {"status": "PASS" if not missing else "FAIL", "source": "backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem", "target": "frontend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem", "missing": missing}


if __name__ == "__main__":
    result = check_connection()
    print(result)
    raise SystemExit(0 if result["status"] == "PASS" else 1)
