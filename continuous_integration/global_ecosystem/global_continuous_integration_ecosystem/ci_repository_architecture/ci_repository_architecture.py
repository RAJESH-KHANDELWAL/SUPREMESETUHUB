"""Canonical Repository CI orchestrating bidirectional Root/Backend/Frontend CI links."""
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
    from foundation.manager import get_manager as get_foundation_manager
    from infrastructure.manager import get_manager as get_infrastructure_manager

    root_to_backend = _load(ROOT / "continuous_integration/root_continuous_integration_backend_continuous_integration_connect.py", "root_to_backend_ci").connect()
    root_to_frontend = _load(ROOT / "continuous_integration/root_continuous_integration_frontend_continuous_integration_connect.py", "root_to_frontend_ci").connect()
    reports = {
        "repository_foundation": get_foundation_manager().health(),
        "repository_infrastructure": get_infrastructure_manager().health(),
        "root_to_backend_ci": root_to_backend,
        "root_to_frontend_ci": root_to_frontend,
    }
    checks = {name: bool(report.get("healthy", report.get("connected", False))) for name, report in reports.items()}
    healthy = all(checks.values())
    return {"name":"THREE-LAYER REPOSITORY ARCHITECTURE CI","status":"PASS" if healthy else "FAIL",
            "checks":checks,"reports":reports,"healthy":healthy}


if __name__ == "__main__":
    import json
    result = run()
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["healthy"] else 1)
