"""Frontend CI: validate Frontend managers and all outgoing CI links."""
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[2]


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run():
    from frontend.foundation.manager import get_manager as foundation_manager
    from frontend.infrastructure.manager import get_manager as infrastructure_manager

    foundation_connector = _load(ROOT / "frontend/foundation/frontend_foundation_backend_foundation_connect.py", "frontend_foundation_backend")
    infrastructure_connector = _load(ROOT / "frontend/infrastructure/frontend_infrastructure_backend_infrastructure_connect.py", "frontend_infrastructure_backend")
    root_connector = _load(ROOT / "continuous_integration/frontend_continuous_integration_root_continuous_integration_connect.py", "frontend_to_root_ci")
    backend_connector = _load(ROOT / "continuous_integration/frontend_continuous_integration_backend_continuous_integration_connect.py", "frontend_to_backend_ci")

    reports = {
        "frontend_foundation": foundation_manager().health(),
        "frontend_infrastructure": infrastructure_manager().health(),
        "foundation_connection": foundation_connector.connect_foundations(),
        "infrastructure_connection": infrastructure_connector.connect_infrastructure(),
        "root_ci_connection": root_connector.connect(),
        "backend_ci_connection": backend_connector.connect(),
    }
    checks = {name: bool(report.get("healthy", report.get("connected", False))) for name, report in reports.items()}
    healthy = all(checks.values())
    return {"name":"FRONTEND LAYER CONNECTION CI","status":"PASS" if healthy else "FAIL",
            "checks":checks,"reports":reports,"healthy":healthy}


if __name__ == "__main__":
    import json
    report = run()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["healthy"] else 1)
