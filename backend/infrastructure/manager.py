"""Backend Infrastructure structural health manager aligned with Root Infrastructure."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
REPOSITORY_ROOT = ROOT.parent.parent
CONNECTIONS = (
    "backend_infrastructure_to_root_infrastructure_connected",
    "root_infrastructure_to_backend_infrastructure_connected",
    "frontend_infrastructure_to_root_infrastructure_connected",
    "root_infrastructure_to_frontend_infrastructure_connected",
    "backend_infrastructure_to_frontend_infrastructure_connected",
    "frontend_infrastructure_to_backend_infrastructure_connected",
)
CANONICAL_MODULES = (
    "__init__.py",
    "controller.py",
    "repository.py",
    "service.py",
    "hostinger_catalog.py",
)


class BackendInfrastructureManager:
    NAME = "BACKEND INFRASTRUCTURE"
    VERSION = "1.4.0"

    def health(self):
        contract_path = ROOT / "architecture_contract.json"
        try:
            contract = json.loads(contract_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            contract = {}

        checks = {
            "package_init": (ROOT / "__init__.py").is_file(),
            "readme": (ROOT / "README.md").is_file(),
            "architecture_contract": contract_path.is_file(),
            "architecture_contract_valid": (
                contract.get("layer") == "backend"
                and contract.get("parent_contract") == "infrastructure/architecture_contract.json"
            ),
            "root_infrastructure_manager_python": (REPOSITORY_ROOT / "infrastructure/manager.py").is_file(),
            "root_infrastructure_manager_php": (REPOSITORY_ROOT / "infrastructure/manager.php").is_file(),
            "repository_python_category": (REPOSITORY_ROOT / "py").is_dir(),
            "repository_php_category": (REPOSITORY_ROOT / "php").is_dir(),
            "backend_python_category": (REPOSITORY_ROOT / "backend/py").is_dir(),
            "backend_php_category": (REPOSITORY_ROOT / "backend/php").is_dir(),
            "global_ecosystem_entry_manager_python": (ROOT / "global_ecosystem/manager.py").is_file(),
            "global_ecosystem_entry_manager_php": (ROOT / "global_ecosystem/manager.php").is_file(),
            "global_ecosystem_manager_python": (
                ROOT / "global_ecosystem/global_infrastructure_ecosystem/manager.py"
            ).is_file(),
            "global_ecosystem_manager_php": (
                ROOT / "global_ecosystem/global_infrastructure_ecosystem/manager.php"
            ).is_file(),
            "backend_global_hostinger_api": (
                REPOSITORY_ROOT / "backend/global_ecosystem/global_hosting_ecosystem/hostinger_api.py"
            ).is_file(),
            "backend_global_nsfwinfra": (
                REPOSITORY_ROOT / "backend/global_ecosystem/nsfwinfra_ecosystem/nsfwinfra.py"
            ).is_file(),
        }

        modules = ROOT / "global_ecosystem/global_infrastructure_ecosystem/modules"
        for filename in CANONICAL_MODULES:
            checks[f"canonical_module_{filename}"] = (modules / filename).is_file()

        declared_connections = contract.get("connections", {})
        checks["contract_has_six_connections"] = (
            len(declared_connections) == len(CONNECTIONS)
            and set(declared_connections) == {
                "backend_to_root", "root_to_backend", "frontend_to_root",
                "root_to_frontend", "backend_to_frontend", "frontend_to_backend",
            }
        )

        for folder in CONNECTIONS:
            base = ROOT / folder
            checks[f"{folder}_directory"] = base.is_dir()
            checks[f"{folder}_python"] = (base / f"{folder}.py").is_file()
            checks[f"{folder}_php"] = (base / f"{folder}.php").is_file()

        healthy = all(checks.values())
        present = sum(
            all(checks.get(f"{folder}_{kind}", False) for kind in ("directory", "python", "php"))
            for folder in CONNECTIONS
        )
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "READY" if healthy else "INCOMPLETE",
            "expected_connection_count": len(CONNECTIONS),
            "present_connection_count": present,
            "python_file_count": sum(checks.get(f"{folder}_python", False) for folder in CONNECTIONS),
            "php_file_count": sum(checks.get(f"{folder}_php", False) for folder in CONNECTIONS),
            "checks": checks,
            "healthy": healthy,
            "provider_operations_enabled": False,
            "runtime_connectivity_verified": False,
        }


def get_manager():
    return BackendInfrastructureManager()


if __name__ == "__main__":
    report = get_manager().health()
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["healthy"] else 1)
