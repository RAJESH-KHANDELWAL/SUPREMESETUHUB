"""Frontend-to-backend Infrastructure structure and contract checker."""
from pathlib import Path


class FrontendInfrastructureToBackendInfrastructureConnector:
    """Validate frontend adapters against canonical backend infrastructure domains."""

    REQUIRED_DOMAINS = (
        "backup", "billing", "content_delivery_network", "containers", "database",
        "domain_name_system", "domains", "email", "file_transfer_protocol",
        "firewall", "hosting", "ip_address_management", "load_balancer", "model",
        "monitoring", "network", "object_storage", "security", "server",
        "transport_layer_security", "storage",
    )

    def __init__(self):
        self.frontend_root = Path(__file__).resolve().parents[1]
        self.repository_root = self.frontend_root.parents[1]
        self.backend_root = self.repository_root / "backend" / "infrastructure"
        self.backend_ecosystem = self.backend_root / "global_ecosystem" / "global_infrastructure_ecosystem"

    def connect(self):
        frontend_files = (
            "__init__.py", "manager.py", "manager.php",
            "frontend_infrastructure_to_backend_infrastructure_connected/frontend_infrastructure_to_backend_infrastructure_connected.py",
            "frontend_infrastructure_to_backend_infrastructure_connected/frontend_infrastructure_to_backend_infrastructure_connected.php",
        )
        frontend_checks = {name: (self.frontend_root / name).is_file() for name in frontend_files}
        frontend_checks["global_ecosystem"] = (self.frontend_root / "global_ecosystem").is_dir()
        backend_checks = {
            "backend_infrastructure_root": self.backend_root.is_dir(),
            "backend_manager_py": (self.backend_root / "manager.py").is_file(),
            "backend_manager_php": (self.backend_root / "manager.php").is_file(),
            "backend_global_ecosystem_manager": (self.backend_root / "global_ecosystem" / "manager.py").is_file(),
            "backend_global_infrastructure_manager": (self.backend_ecosystem / "manager.py").is_file(),
        }
        domain_checks = {name: (self.backend_ecosystem / name).is_dir() for name in self.REQUIRED_DOMAINS}
        frontend_healthy = all(frontend_checks.values())
        backend_healthy = all(backend_checks.values()) and all(domain_checks.values())
        return {
            "name": "FRONTEND-TO-BACKEND INFRASTRUCTURE CONNECTOR",
            "frontend": {"checks": frontend_checks, "healthy": frontend_healthy},
            "backend": {"checks": backend_checks, "domain_checks": domain_checks,
                        "expected_domain_count": len(self.REQUIRED_DOMAINS),
                        "present_domain_count": sum(domain_checks.values()), "healthy": backend_healthy},
            "connected": frontend_healthy and backend_healthy,
            "connection_type": "local structure and contract validation; no provider mutations",
        }


def connect_infrastructure():
    return FrontendInfrastructureToBackendInfrastructureConnector().connect()


if __name__ == "__main__":
    import json
    report = connect_infrastructure()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["connected"] else 1)
