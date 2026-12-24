"""Validate the frontend to root Global Infrastructure Ecosystem directory connection."""
from pathlib import Path


def check_connection():
    current = Path(__file__).resolve()
    root = next((p for p in current.parents if (p / "continuous_integration").is_dir() and (p / "backend").is_dir() and (p / "frontend").is_dir()), None)
    if root is None:
        return {"status": "FAIL", "reason": "Repository root not found"}
    source = root / "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem"
    target = root / "infrastructure/global_ecosystem/global_infrastructure_ecosystem"
    missing = [str(p.relative_to(root)) for p in (source, target) if not p.is_dir()]
    return {"status": "PASS" if not missing else "FAIL", "source": "frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem", "target": "infrastructure/global_ecosystem/global_infrastructure_ecosystem", "missing": missing}


if __name__ == "__main__":
    result = check_connection()
    print(result)
    raise SystemExit(0 if result["status"] == "PASS" else 1)
