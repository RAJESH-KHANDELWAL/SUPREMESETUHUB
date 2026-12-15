"""Health manager for the REBACKUP metadata orchestration ecosystem."""
from pathlib import Path


class RebackupEcosystemManager:
    NAME = "GLOBAL REBACKUP ECOSYSTEM"
    VERSION = "1.1.0"

    def __init__(self):
        self.root = Path(__file__).resolve().parent
        self.domain_root = self.root.parents[1]

    def health(self):
        required = ("__init__.py", "manager.py", "manager.php")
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
        checks["metadata_model"] = (self.domain_root / "model.py").is_file()
        checks["metadata_service"] = (self.domain_root / "service.py").is_file()
        checks["metadata_controller"] = (self.domain_root / "controller.py").is_file()
        healthy = all(checks.values())
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "ecosystem_id": "global-rebackup-ecosystem",
            "status": "READY" if healthy else "INCOMPLETE",
            "checks": checks,
            "healthy": healthy,
            "implementation_status": "METADATA_ORCHESTRATION_ONLY",
            "provider_operations_enabled": False,
            "execution_enabled": False,
        }


def get_manager():
    return RebackupEcosystemManager()
