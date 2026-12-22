"""Canonical Repository CI validating all six directional CI connections."""
from pathlib import Path
import sys
import importlib.util

ROOT = Path(__file__).resolve().parents[4]
sys.path.insert(0, str(ROOT))


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run():
    from foundation.manager import get_manager as foundation_manager
    from infrastructure.manager import get_manager as infrastructure_manager

    ci = ROOT / "continuous_integration"
    connectors = {
        "root_to_backend": ("root_continuous_integration_backend_continuous_integration_connect.py", "root_to_backend_ci"),
        "backend_to_root": ("backend_continuous_integration_root_continuous_integration_connect.py", "backend_to_root_ci"),
        "root_to_frontend": ("root_continuous_integration_frontend_continuous_integration_connect.py", "root_to_frontend_ci"),
        "frontend_to_root": ("frontend_continuous_integration_root_continuous_integration_connect.py", "frontend_to_root_ci"),
        "backend_to_frontend": ("backend_continuous_integration_frontend_continuous_integration_connect.py", "backend_to_frontend_ci"),
        "frontend_to_backend": ("frontend_continuous_integration_backend_continuous_integration_connect.py", "frontend_to_backend_ci"),
    }
    connection_reports = {}
    for key, (filename, module_name) in connectors.items():
        module = _load(ci / filename, module_name)
        connection_reports[key] = module.connect()

    reports = {
        "repository_foundation": foundation_manager().health(),
        "repository_infrastructure": infrastructure_manager().health(),
        **connection_reports,
    }
    checks = {name: bool(report.get("healthy", report.get("connected", False))) for name, report in reports.items()}
    healthy = all(checks.values())
    return {
        "name": "THREE-LAYER REPOSITORY ARCHITECTURE CI",
        "scope": ["repository", "backend", "frontend"],
        "connection_directions": list(connectors),
        "status": "PASS" if healthy else "FAIL",
        "checks": checks, "reports": reports, "healthy": healthy,
        "provider_operations_enabled": False,
    }


if __name__ == "__main__":
    import json
    result = run()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["healthy"] else 1)
