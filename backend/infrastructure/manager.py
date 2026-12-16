"""Backend Infrastructure structural health manager."""
from pathlib import Path

class BackendInfrastructureManager:
    NAME = "BACKEND INFRASTRUCTURE"
    VERSION = "1.2.0"

    def __init__(self):
        self.root = Path(__file__).resolve().parent
        self.global_root = self.root / "global_ecosystem"
        self.ecosystem = self.global_root / "global_infrastructure_ecosystem"
        self.modules = self.ecosystem / "modules"

    def health(self):
        required_modules = ("__init__.py", "controller.py", "repository.py", "service.py", "hostinger_catalog.py")
        checks = {f"canonical_module_{name}": (self.modules / name).is_file() for name in required_modules}
        checks["root_compatibility_package"] = (self.root / "__init__.py").is_file()
        checks["global_ecosystem_entry_manager"] = (self.global_root / "manager.py").is_file()
        checks["global_ecosystem_manager"] = (self.ecosystem / "manager.py").is_file()
        checks["global_ecosystem_manager_php"] = (self.ecosystem / "manager.php").is_file()
        backend_global = self.root.parent / "global_ecosystem"
        checks["backend_global_hostinger_api"] = (backend_global / "global_hosting_ecosystem" / "hostinger_api.py").is_file()
        checks["backend_global_nsfwinfra"] = (backend_global / "nsfwinfra_ecosystem" / "nsfwinfra.py").is_file()
        ecosystem_report = None
        if checks["global_ecosystem_manager"]:
            try:
                from .global_ecosystem.global_infrastructure_ecosystem.manager import get_manager
                ecosystem_report = get_manager().health()
                checks["global_ecosystem_healthy"] = bool(ecosystem_report.get("healthy"))
            except Exception as exc:
                checks["global_ecosystem_healthy"] = False
                ecosystem_report = {"error": str(exc)}
        else:
            checks["global_ecosystem_healthy"] = False
        healthy = all(checks.values())
        return {
            "name": self.NAME, "version": self.VERSION,
            "status": "READY" if healthy else "INCOMPLETE",
            "expected_domain_count": (ecosystem_report or {}).get("expected_domain_count", 0),
            "present_domain_count": (ecosystem_report or {}).get("present_domain_count", 0),
            "expected_global_package_count": (ecosystem_report or {}).get("expected_global_package_count", 0),
            "present_global_package_count": (ecosystem_report or {}).get("present_global_package_count", 0),
            "checks": checks, "ecosystem": ecosystem_report,
            "healthy": healthy, "provider_operations_enabled": False,
        }

def get_manager():
    return BackendInfrastructureManager()
