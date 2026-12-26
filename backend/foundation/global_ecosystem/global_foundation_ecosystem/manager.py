"""Backend Global Foundation Ecosystem manager."""
from pathlib import Path

FOUNDATION_DOMAINS = (
    "android", "audit", "backup", "core", "database", "dependencies",
    "file_manager", "history", "identity", "operating_system",
    "rebackup", "recovery", "redatabase", "registry", "rehistory",
    "rerecovery", "resecurity", "restorage", "resync", "security",
    "storage", "sync",
)


class GlobalFoundationEcosystemManager:
    NAME = "BACKEND GLOBAL FOUNDATION ECOSYSTEM"
    VERSION = "1.5.0"
    IMPLEMENTATION_STATUS = "MIXED_INTEGRATION_AND_SCAFFOLD"

    def __init__(self):
        self.root = Path(__file__).resolve().parent
        self.status = "READY"

    def initialize(self):
        return self.health()

    def health(self):
        checks = {
            name: (self.root / name).is_file()
            for name in ("__init__.py", "manager.py", "manager.php")
        }
        domain_details = {}
        for name in FOUNDATION_DOMAINS:
            package = self.root / name / "global_ecosystem" / f"global_{name}_ecosystem"
            files = {
                item: (package / item).is_file()
                for item in ("README.md", "__init__.py", "manager.py", "manager.php")
            }
            domain_details[name] = files
            checks[f"domain_{name}"] = package.is_dir()
            checks[f"domain_{name}_package_init"] = files["__init__.py"]
            checks[f"domain_{name}_python_manager"] = files["manager.py"]
            checks[f"domain_{name}_php_manager"] = files["manager.php"]

        healthy = all(checks.values())
        self.status = "READY" if healthy else "INCOMPLETE"
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": self.status,
            "expected_domain_count": len(FOUNDATION_DOMAINS),
            "present_domain_count": sum(
                checks[f"domain_{name}"] for name in FOUNDATION_DOMAINS
            ),
            "implementation_status": self.IMPLEMENTATION_STATUS,
            "provider_operations_enabled": False,
            "domain_files": domain_details,
            "checks": checks,
            "healthy": healthy,
        }

    def shutdown(self):
        self.status = "STOPPED"
        return {"name": self.NAME, "status": self.status}


def get_manager():
    return GlobalFoundationEcosystemManager()
