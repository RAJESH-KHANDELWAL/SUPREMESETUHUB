"""Frontend CI: validate Frontend managers and bidirectional Root CI connection."""
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[2]


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run():
    foundation_connector = _load(ROOT / "frontend/foundation/frontend_foundation_backend_foundation_connect.py", "frontend_foundation_backend")
    infrastructure_connector = _load(ROOT / "frontend/infrastructure/frontend_infrastructure_backend_infrastructure_connect.py", "frontend_infrastructure_backend")
    root_ci_connector = _load(ROOT / "continuous_integration/frontend_continuous_integration_root_continuous_integration_connect.py", "frontend_to_root_ci")
    from frontend.foundation.manager import get_manager as frontend_foundation_manager
    from frontend.infrastructure.manager import get_manager as frontend_infrastructure_manager

    foundation = foundation_connector.connect_foundations()
    infrastructure = infrastructure_connector.connect_infrastructure()
    root_connection = root_ci_connector.connect()
    managers = {
        "frontend_foundation": frontend_foundation_manager().health(),
        "frontend_infrastructure": frontend_infrastructure_manager().health(),
    }
    checks = {
        "foundation_connected": bool(foundation.get("connected")),
        "infrastructure_connected": bool(infrastructure.get("connected")),
        "root_ci_connected": bool(root_connection.get("connected")),
        "frontend_foundation_healthy": bool(managers["frontend_foundation"].get("healthy")),
        "frontend_infrastructure_healthy": bool(managers["frontend_infrastructure"].get("healthy")),
    }
    healthy = all(checks.values())
    return {"name":"FRONTEND LAYER CONNECTION CI","status":"PASS" if healthy else "FAIL",
            "checks":checks,"foundation":foundation,"infrastructure":infrastructure,
            "root_ci_connection":root_connection,"managers":managers,"healthy":healthy}


if __name__ == "__main__":
    import json
    report = run()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["healthy"] else 1)
