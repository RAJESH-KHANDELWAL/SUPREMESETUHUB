"""Repository-wide Infrastructure manager; validates all layer adapters."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY_CI = ROOT / "continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_repository_architecture"


class RepositoryInfrastructureManager:
    NAME = "REPOSITORY INFRASTRUCTURE"
    VERSION = "1.0.2"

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
            "backend_to_frontend_connector_php": (ROOT / "backend/infrastructure/backend_infrastructure_frontend_infrastructure_connect.php").is_file(),
            "frontend_to_backend_connector_py": (ROOT / "frontend/infrastructure/frontend_infrastructure_backend_infrastructure_connect.py").is_file(),
            "frontend_to_backend_connector_php": (ROOT / "frontend/infrastructure/frontend_infrastructure_backend_infrastructure_connect.php").is_file(),
            "repository_ci_python": (REPOSITORY_CI / "ci_repository_architecture.py").is_file(),
            "repository_ci_php": (REPOSITORY_CI / "ci_repository_architecture.php").is_file(),
            "backend_ci_python": (ROOT / "backend/continuous_integration/ci_layer_connections.py").is_file(),
            "backend_ci_php": (ROOT / "backend/continuous_integration/ci_layer_connections.php").is_file(),
            "frontend_ci_python": (ROOT / "frontend/continuous_integration/ci_layer_connections.py").is_file(),
            "frontend_ci_php": (ROOT / "frontend/continuous_integration/ci_layer_connections.php").is_file(),
            "repository_workflow": (ROOT / ".github/workflows/repository-architecture.yml").is_file(),
            "repository_workflow_source": (ROOT / "workflow/repository-architecture.yml").is_file(),
            "backend_workflow": (ROOT / "backend/.github/workflows/backend-layer-connections.yml").is_file(),
            "backend_workflow_source": (ROOT / "backend/workflow/backend-layer-connections.yml").is_file(),
            "frontend_workflow": (ROOT / "frontend/.github/workflows/frontend-layer-connections.yml").is_file(),
            "frontend_workflow_source": (ROOT / "frontend/workflow/frontend-layer-connections.yml").is_file(),
            "repository_tests": (ROOT / "test/test_repository_architecture.py").is_file(),
        }
        healthy = all(checks.values())
        return {
            "name": self.NAME, "version": self.VERSION,
            "status": "READY" if healthy else "INCOMPLETE",
            "checks": checks, "healthy": healthy,
            "provider_operations_enabled": False,
        }


def get_manager():
    return RepositoryInfrastructureManager()
