"""Structural-only health manager for Database Global Ecosystem."""
from pathlib import Path


class DatabaseEcosystemManager:
    NAME = "DATABASE GLOBAL ECOSYSTEM"
    VERSION = "1.0.0"
    ECOSYSTEM_ID = "global-database-ecosystem"
    STATUS = "STRUCTURE_SCAFFOLD_ONLY"

    def __init__(self):
        self.root = Path(__file__).resolve().parent
        self.domain_root = self.root.parents[1]

    def health(self):
        required = ("README.md", "__init__.py", "manager.py", "manager.php")
        checks = {
            f"package_file_{name}": (self.root / name).is_file()
            for name in required
        }
        checks["parent_global_ecosystem_package"] = (
            self.root.parent / "__init__.py"
        ).is_file()
        checks["domain_package_initializer"] = (
            self.domain_root / "__init__.py"
        ).is_file()
        healthy = all(checks.values())
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "ecosystem_id": self.ECOSYSTEM_ID,
            "status": "READY" if healthy else "INCOMPLETE",
            "checks": checks,
            "healthy": healthy,
            "implementation_status": self.STATUS,
            "provider_operations_enabled": False,
        }


def get_manager():
    return DatabaseEcosystemManager()


__all__ = ["DatabaseEcosystemManager", "get_manager"]
