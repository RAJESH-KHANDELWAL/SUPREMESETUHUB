"""Backend-to-frontend Infrastructure structure and contract checker."""
from pathlib import Path


class BackendInfrastructureFrontendInfrastructureConnector:
    """Validate canonical backend service domains and frontend adapters.

    This checks repository structure only. It does not call providers, change
    infrastructure, or claim external services are operational.
    """

    REQUIRED_DOMAINS = (
        "backup", "billing", "content_delivery_network", "containers", "database",
        "domain_name_system", "domains", "email", "file_transfer_protocol",
        "firewall", "hosting", "ip_address_management", "load_balancer", "model",
        "monitoring", "network", "object_storage", "security", "server",
        "transport_layer_security", "storage",
    )

    def __init__(self):
        self.backend_root = Path(__file__).resolve().parents[1]
        self.repository_root = self.backend_root.parent.parent
        self.frontend_root = self.repository_root / "frontend" / "infrastructure"
        self.backend_ecosystem = self.backend_root / "global_ecosystem" / "global_infrastructure_ecosystem"
        self.frontend_ecosystem = self.frontend_root / "global_ecosystem" / "global_infrastructure_ecosystem"

    def connect(self):
        backend_files = (
            "__init__.py", "manager.py", "manager.php",
            "backend_infrastructure_to_frontend_infrastructure_connected/backend_infrastructure_to_frontend_infrastructure_connected.py",
            "backend_infrastructure_to_frontend_infrastructure_connected/backend_infrastructure_to_frontend_infrastructure_connected.php",
        )
        backend_checks = {name: (self.backend_root / name).is_file() for name in backend_files}
        backend_checks["global_ecosystem"] = self.backend_ecosystem.is_dir()

        frontend_files = (
            "__init__.py", "manager.py", "manager.php",
            "frontend_infrastructure_backend_infrastructure_connect.py",
            "frontend_infrastructure_backend_infrastructure_connect.php",
        )
        frontend_checks = {name: (self.frontend_root / name).is_file() for name in frontend_files}
        frontend_checks["global_ecosystem"] = self.frontend_ecosystem.is_dir()
        frontend_checks["global_infrastructure_ecosystem_manager"] = (self.frontend_ecosystem / "manager.py").is_file()

        domain_checks = {name: (self.backend_ecosystem / name).is_dir() for name in self.REQUIRED_DOMAINS}
        backend_healthy = all(backend_checks.values()) and all(domain_checks.values())
        frontend_healthy = all(frontend_checks.values())
        return {
            "name": "BACKEND-FRONTEND INFRASTRUCTURE CONNECTOR",
            "backend": {"checks": backend_checks, "domain_checks": domain_checks,
                        "expected_domain_count": len(self.REQUIRED_DOMAINS),
                        "present_domain_count": sum(domain_checks.values()), "healthy": backend_healthy},
            "frontend": {"checks": frontend_checks, "healthy": frontend_healthy},
            "connected": backend_healthy and frontend_healthy,
            "connection_type": "local structure and contract validation; no provider mutations",
        }


def connect_infrastructure():
    return BackendInfrastructureFrontendInfrastructureConnector().connect()


if __name__ == "__main__":
    import json
    report = connect_infrastructure()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
