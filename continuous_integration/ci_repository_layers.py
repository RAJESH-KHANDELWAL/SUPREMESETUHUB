"""Repository-wide CI orchestrator for Root, Backend, and Frontend layers."""
from foundation.manager import get_manager as get_repository_foundation_manager
from infrastructure.manager import get_manager as get_repository_infrastructure_manager
from backend.continuous_integration.ci_layer_connections import run as run_backend_ci
from frontend.continuous_integration.ci_layer_connections import run as run_frontend_ci


def run():
    reports = {
        "repository_foundation": get_repository_foundation_manager().health(),
        "repository_infrastructure": get_repository_infrastructure_manager().health(),
        "backend_connections": run_backend_ci(),
        "frontend_connections": run_frontend_ci(),
    }
    checks = {
        "repository_foundation_healthy": bool(reports["repository_foundation"].get("healthy")),
        "repository_infrastructure_healthy": bool(reports["repository_infrastructure"].get("healthy")),
        "backend_connections_healthy": bool(reports["backend_connections"].get("healthy")),
        "frontend_connections_healthy": bool(reports["frontend_connections"].get("healthy")),
    }
    healthy = all(checks.values())
    return {
        "name": "SUPREMESETUHUB REPOSITORY LAYER CI",
        "scope": ["repository", "backend", "frontend"],
        "status": "PASS" if healthy else "FAIL",
        "checks": checks,
        "reports": reports,
        "healthy": healthy,
        "provider_operations_enabled": False,
    }


if __name__ == "__main__":
    import json
    report = run()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["healthy"] else 1)
