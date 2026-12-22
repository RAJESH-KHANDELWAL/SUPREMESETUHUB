"""Repository-wide Infrastructure manager; validates layer boundaries."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class RepositoryInfrastructureManager:
    NAME = "REPOSITORY INFRASTRUCTURE"
    VERSION = "1.0.0"

    def health(self):
        checks = {
            "repository_foundation_python": (ROOT / "foundation/manager.py").is_file(),
            "repository_foundation_php": (ROOT / "foundation/manager.php").is_file(),
            "architecture_contract": (ROOT / "foundation/architecture_contract.json").is_file(),
            "backend_infrastructure_python": (ROOT / "backend/infrastructure/manager.py").is_file(),
            "backend_infrastructure_php": (ROOT / "backend/infrastructure/manager.php").is_file(),
            "frontend_infrastructure_python": (ROOT / "frontend/infrastructure/manager.py").is_file(),
            "frontend_infrastructure_php": (ROOT / "frontend/infrastructure/manager.php").is_file(),
            "backend_to_frontend_connector_py": (ROOT / "backend/infrastructure/backend_infrastructure_frontend_infrastructure_connect.py").is_file(),
            "frontend_to_backend_connector_py": (ROOT / "frontend/infrastructure/frontend_infrastructure_backend_infrastructure_connect.py").is_file(),
            "repository_ci": (ROOT / "continuous_integration").is_dir(),
            "repository_tests": (ROOT / "test").is_dir(),
        }
        return {"name": self.NAME, "version": self.VERSION,
                "status": "READY" if all(checks.values()) else "INCOMPLETE",
                "checks": checks, "healthy": all(checks.values()),
                "provider_operations_enabled": False}

def get_manager():
    return RepositoryInfrastructureManager()
