"""Backend Foundation central manager."""
from pathlib import Path


class BackendFoundationManager:
    NAME = "BACKEND FOUNDATION"
    VERSION = "1.0.1"

    def __init__(self):
        self.root = Path(__file__).resolve().parent
        self.status = "READY"

    def initialize(self):
        self.status = "RUNNING"
        return self.health()

    def health(self):
        checks = {
            name: (self.root / name).exists()
            for name in ("__init__.py", "manager.py", "manager.php", "global_ecosystem")
        }
        healthy = all(checks.values())
        return {
            "name": self.NAME, "version": self.VERSION,
            "status": "READY" if healthy else "INCOMPLETE",
            "checks": checks, "healthy": healthy,
        }

    def get_global_ecosystem_manager(self):
        from .global_ecosystem.manager import GlobalEcosystemManager
        return GlobalEcosystemManager()

    def shutdown(self):
        self.status = "STOPPED"
        return {"name": self.NAME, "status": self.status}


def get_manager():
    return BackendFoundationManager()
