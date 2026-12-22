"""Frontend Foundation structural manager; browser runtime remains separate."""
from pathlib import Path


class FrontendFoundationManager:
    NAME = "FRONTEND FOUNDATION"
    VERSION = "1.0.1"

    def __init__(self):
        self.root = Path(__file__).resolve().parent

    def initialize(self):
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
        from .global_ecosystem.manager import FrontendGlobalEcosystemManager
        return FrontendGlobalEcosystemManager()


def get_manager():
    return FrontendFoundationManager()
