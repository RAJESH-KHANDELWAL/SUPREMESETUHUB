"""Backend CI: validate Backend managers and cross-layer contracts."""
from pathlib import Path
import importlib.util

ROOT = Path(__file__).resolve().parents[2]


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def run():
    foundation_connector = _load(
        ROOT / "backend/foundation/backend_foundation_frontend_foundation_connect.py",
        "backend_foundation_frontend",
    )
    infrastructure_connector = _load(
        ROOT / "backend/infrastructure/backend_infrastructure_frontend_infrastructure_connect.py",
        "backend_infrastructure_frontend",
    )
    from backend.foundation.manager import get_manager as backend_foundation_manager
    from backend.infrastructure.manager import get_manager as backend_infrastructure_manager

    foundation = foundation_connector.connect_foundations()
    infrastructure = infrastructure_connector.connect_infrastructure()
    managers = {
        "backend_foundation": backend_foundation_manager().health(),
        "backend_infrastructure": backend_infrastructure_manager().health(),
    }
    checks = {
        "foundation_connected": bool(foundation.get("connected")),
        "infrastructure_connected": bool(infrastructure.get("connected")),
        "backend_foundation_healthy": bool(managers["backend_foundation"].get("healthy")),
        "backend_infrastructure_healthy": bool(managers["backend_infrastructure"].get("healthy")),
    }
    healthy = all(checks.values())
    return {
        "name": "BACKEND LAYER CONNECTION CI",
        "status": "PASS" if healthy else "FAIL",
        "checks": checks, "foundation": foundation,
        "infrastructure": infrastructure, "managers": managers,
        "healthy": healthy,
    }


if __name__ == "__main__":
    import json
    report = run()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["healthy"] else 1)
