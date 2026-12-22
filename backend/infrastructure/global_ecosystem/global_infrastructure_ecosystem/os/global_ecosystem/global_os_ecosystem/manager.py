"""Structural health manager for the Global OS Infrastructure Ecosystem."""
from pathlib import Path


class GlobalOSEcosystemManager:
    NAME = "GLOBAL OS ECOSYSTEM"
    VERSION = "1.0.0"

    def __init__(self):
        self.root = Path(__file__).resolve().parent

    def health(self):
        required = ("README.md", "__init__.py", "manager.py", "manager.php")
        checks = {f"package_file_{name}": (self.root / name).is_file() for name in required}
        checks["os_domain_readme"] = (self.root.parents[2] / "README.md").is_file()
        healthy = all(checks.values())
        return {
            "name": self.NAME, "version": self.VERSION,
            "ecosystem_id": "global-os-ecosystem",
            "status": "READY" if healthy else "INCOMPLETE",
            "checks": checks, "healthy": healthy,
            "implementation_status": "STRUCTURE_SCAFFOLD_ONLY",
            "host_probing_enabled": False, "provider_operations_enabled": False,
        }


def get_manager():
    return GlobalOSEcosystemManager()
