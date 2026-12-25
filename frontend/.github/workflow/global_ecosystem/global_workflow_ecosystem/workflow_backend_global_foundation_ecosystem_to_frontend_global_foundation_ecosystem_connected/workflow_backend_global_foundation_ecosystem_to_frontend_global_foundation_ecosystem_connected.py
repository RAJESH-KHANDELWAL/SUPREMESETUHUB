"""BACKEND global foundation ecosystem to FRONTEND global foundation ecosystem connection check."""
from pathlib import Path
import json

def repository_root():
    for parent in Path(__file__).resolve().parents:
        if (parent / "backend/.github/workflows/global_ecosystem/global_workflow_ecosystem").is_dir():
            return parent
    raise RuntimeError("Repository root was not found")

ROOT = repository_root()
PATHS = {
    "backend_global_workflow_ecosystem": ROOT / "backend/.github/workflows/global_ecosystem/global_workflow_ecosystem",
    "frontend_global_workflow_ecosystem": ROOT / "frontend/.github/workflows/global_ecosystem/global_workflow_ecosystem",
    "backend_foundation_domain": ROOT / "backend/foundation",
    "frontend_foundation_domain": ROOT / "frontend/foundation",
}

def connect():
    checks = {name: path.is_dir() for name, path in PATHS.items()}
    connected = all(checks.values())
    return {
        "name": "BACKEND_GLOBAL_FOUNDATION_ECOSYSTEM_TO_FRONTEND_GLOBAL_FOUNDATION_ECOSYSTEM_CONNECTED",
        "source": "backend",
        "target": "frontend",
        "domain": "foundation",
        "checks": checks,
        "connected": connected,
        "status": "PASS" if connected else "FAIL",
    }

if __name__ == "__main__":
    report = connect()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
