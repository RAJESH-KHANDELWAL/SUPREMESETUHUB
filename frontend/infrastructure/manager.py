"""Frontend Infrastructure structural manager."""
from pathlib import Path


class FrontendInfrastructureManager:
    NAME = "FRONTEND INFRASTRUCTURE"
    VERSION = "1.1.0"

    def __init__(self):
        self.root = Path(__file__).resolve().parent

    def initialize(self):
        return self.health()

    def health(self):
        required_files = (
            "__init__.py", "manager.py", "manager.php",
            "frontend_infrastructure_to_backend_infrastructure_connected/frontend_infrastructure_to_backend_infrastructure_connected.py",
            "frontend_infrastructure_to_backend_infrastructure_connected/frontend_infrastructure_to_backend_infrastructure_connected.php",
        )
        checks = {name: (self.root / name).is_file() for name in required_files}
        checks["global_ecosystem"] = (self.root / "global_ecosystem").is_dir()
        healthy = all(checks.values())
        return {
            "name": self.NAME, "version": self.VERSION,
            "status": "READY" if healthy else "INCOMPLETE",
            "checks": checks, "healthy": healthy,
            "provider_operations_enabled": False,
        }

    def get_global_ecosystem_manager(self):
        from .global_ecosystem.manager import FrontendGlobalInfrastructureEcosystemManager
        return FrontendGlobalInfrastructureEcosystemManager()

    def shutdown(self):
        return {"name": self.NAME, "status": "STOPPED"}


def get_manager():
    return FrontendInfrastructureManager()
