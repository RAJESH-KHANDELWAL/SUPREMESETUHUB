"""Root Infrastructure manager for the six direct layer connections."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CONNECTIONS = (
    "backend_infrastructure_to_root_infrastructure_connected",
    "root_infrastructure_to_backend_infrastructure_connected",
    "frontend_infrastructure_to_root_infrastructure_connected",
    "root_infrastructure_to_frontend_infrastructure_connected",
    "backend_infrastructure_to_frontend_infrastructure_connected",
    "frontend_infrastructure_to_backend_infrastructure_connected",
)

class RepositoryInfrastructureManager:
    NAME = "REPOSITORY INFRASTRUCTURE"
    VERSION = "1.1.0"

    def health(self):
        checks = {"package_init": (ROOT / "__init__.py").is_file()}
        for folder in CONNECTIONS:
            base = ROOT / folder
            checks[f"{folder}_directory"] = base.is_dir()
            checks[f"{folder}_python"] = (base / f"{folder}.py").is_file()
            checks[f"{folder}_php"] = (base / f"{folder}.php").is_file()
        healthy = all(checks.values())
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "READY" if healthy else "INCOMPLETE",
            "checks": checks,
            "healthy": healthy,
            "connection_count": len(CONNECTIONS),
            "python_file_count": sum(checks.get(f"{folder}_python", False) for folder in CONNECTIONS),
            "php_file_count": sum(checks.get(f"{folder}_php", False) for folder in CONNECTIONS),
            "global_ecosystem_modified": False,
        }

def get_manager():
    return RepositoryInfrastructureManager()

if __name__ == "__main__":
    import json
    report = get_manager().health()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["healthy"] else 1)
