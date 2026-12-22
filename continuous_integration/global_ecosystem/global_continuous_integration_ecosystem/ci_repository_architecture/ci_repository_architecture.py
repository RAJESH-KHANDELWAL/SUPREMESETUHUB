"""Repository-level CI for all three architecture layers."""
from pathlib import Path
import sys
ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))
from foundation.manager import get_manager as get_foundation_manager
from infrastructure.manager import get_manager as get_infrastructure_manager
from backend.continuous_integration.ci_layer_connections import run as run_backend_ci
from frontend.continuous_integration.ci_layer_connections import run as run_frontend_ci

def run():
    reports = [
        get_foundation_manager().health(),
        get_infrastructure_manager().health(),
        run_backend_ci(),
        run_frontend_ci(),
    ]
    healthy = all(report.get("healthy") for report in reports)
    return {"name": "THREE-LAYER REPOSITORY ARCHITECTURE CI",
            "status": "PASS" if healthy else "FAIL", "reports": reports, "healthy": healthy}

if __name__ == "__main__":
    import json
    result = run()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["healthy"] else 1)
