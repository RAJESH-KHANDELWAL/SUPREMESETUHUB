"""Backend Global Ecosystem manager after foundation consolidation."""
from pathlib import Path

# These legacy domain folders must not be duplicated beside the canonical
# global_foundation_ecosystem package. The canonical package itself owns them.
CONSOLIDATED_DOMAIN_FOLDERS = (
    "audit", "core", "dependencies", "file_manager",
    "identity", "registry", "security",
)


class GlobalEcosystemManager:
    NAME = "BACKEND GLOBAL ECOSYSTEM"
    VERSION = "1.4.0"

    def __init__(self):
        self.root = Path(__file__).resolve().parent
        self.status = "READY"

    def initialize(self):
        self.status = "RUNNING"
        result = self.health()
        self.status = result["status"]
        return result

    def health(self):
        foundation = self.root / "global_foundation_ecosystem"
        checks = {
            "package_init": (self.root / "__init__.py").is_file(),
            "manager_python": (self.root / "manager.py").is_file(),
            "manager_php": (self.root / "manager.php").is_file(),
            "global_foundation_ecosystem": foundation.is_dir(),
            "foundation_domains_consolidated": all(
                not (self.root / name).exists()
                for name in CONSOLIDATED_DOMAIN_FOLDERS
            ),
        }
        healthy = all(checks.values())
        self.status = "READY" if healthy else "INCOMPLETE"
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": self.status,
            "checks": checks,
            "healthy": healthy,
        }

    def get_global_foundation_manager(self):
        from .global_foundation_ecosystem.manager import GlobalFoundationEcosystemManager
        return GlobalFoundationEcosystemManager()


def get_manager():
    return GlobalEcosystemManager()
