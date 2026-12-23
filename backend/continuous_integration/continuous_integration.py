"""Backend CI: validate Backend managers and all outgoing CI links."""
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[2]


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run():
    from backend.foundation.manager import get_manager as foundation_manager
    from backend.infrastructure.manager import get_manager as infrastructure_manager

    foundation_connector = _load(ROOT / "backend/foundation/backend_foundation_frontend_foundation_connect.py", "backend_foundation_frontend")
    infrastructure_connector = _load(ROOT / "backend/infrastructure/backend_infrastructure_frontend_infrastructure_connect.py", "backend_infrastructure_frontend")
    root_connector = _load(ROOT / "continuous_integration/backend_continuous_integration_root_continuous_integration_connect.py", "backend_to_root_ci")
    frontend_connector = _load(ROOT / "continuous_integration/backend_continuous_integration_frontend_continuous_integration_connect.py", "backend_to_frontend_ci")

    reports = {
        "backend_foundation": foundation_manager().health(),
        "backend_infrastructure": infrastructure_manager().health(),
        "foundation_connection": foundation_connector.connect_foundations(),
        "infrastructure_connection": infrastructure_connector.connect_infrastructure(),
        "root_ci_connection": root_connector.connect(),
        "frontend_ci_connection": frontend_connector.connect(),
    }
    checks = {name: bool(report.get("healthy", report.get("connected", False))) for name, report in reports.items()}
    healthy = all(checks.values())
    return {"name":"BACKEND LAYER CONNECTION CI","status":"PASS" if healthy else "FAIL",
            "checks":checks,"reports":reports,"healthy":healthy}


if __name__ == "__main__":
    import json
    report = run()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["healthy"] else 1)
