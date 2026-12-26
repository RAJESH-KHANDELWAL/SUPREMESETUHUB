"""Backend Foundation manager aligned with the repository Foundation contract."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
FOUNDATION = ROOT / "backend" / "foundation"

CONNECTION_FILES = {
    "root_to_backend": ("root_foundation_to_backend_foundation_connected", "root_foundation_to_backend_foundation_connected.py", "root_foundation_to_backend_foundation_connected.php"),
    "backend_to_root": ("backend_foundation_to_root_foundation_connected", "backend_foundation_to_root_foundation_connected.py", "backend_foundation_to_root_foundation_connected.php"),
    "backend_to_frontend": ("backend_foundation_to_frontend_foundation_connected", "backend_foundation_to_frontend_foundation_connected.py", "backend_foundation_to_frontend_foundation_connected.php"),
    "frontend_to_backend": ("frontend_foundation_to_backend_foundation_connected", "frontend_foundation_to_backend_foundation_connected.py", "frontend_foundation_to_backend_foundation_connected.php"),
}


class BackendFoundationManager:
    NAME = "BACKEND FOUNDATION"
    VERSION = "1.1.0"

    def __init__(self):
        self.status = "READY"

    def initialize(self):
        self.status = "RUNNING"
        return self.health()

    def health(self):
        contract_path = FOUNDATION / "architecture_contract.json"
        try:
            contract = json.loads(contract_path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            contract = {}
        checks = {
            "foundation_package": (FOUNDATION / "__init__.py").is_file(),
            "foundation_manager_python": (FOUNDATION / "manager.py").is_file(),
            "foundation_manager_php": (FOUNDATION / "manager.php").is_file(),
            "architecture_contract": contract_path.is_file(),
            "architecture_contract_valid": contract.get("layer") == "backend",
            "global_ecosystem": (FOUNDATION / "global_ecosystem").is_dir(),
            "global_ecosystem_manager_python": (FOUNDATION / "global_ecosystem/manager.py").is_file(),
            "global_ecosystem_manager_php": (FOUNDATION / "global_ecosystem/manager.php").is_file(),
            "root_foundation_manager_python": (ROOT / "foundation/manager.py").is_file(),
            "root_foundation_manager_php": (ROOT / "foundation/manager.php").is_file(),
            "frontend_foundation_manager_python": (ROOT / "frontend/foundation/manager.py").is_file(),
            "frontend_foundation_manager_php": (ROOT / "frontend/foundation/manager.php").is_file(),
        }
        for direction, (folder, py_file, php_file) in CONNECTION_FILES.items():
            base = FOUNDATION / folder
            checks[f"{direction}_folder"] = base.is_dir()
            checks[f"{direction}_python"] = (base / py_file).is_file()
            checks[f"{direction}_php"] = (base / php_file).is_file()
        healthy = all(checks.values())
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "READY" if healthy else "INCOMPLETE",
            "checks": checks,
            "healthy": healthy,
            "contract": contract,
        }

    def get_global_ecosystem_manager(self):
        from .global_ecosystem.manager import GlobalEcosystemManager
        return GlobalEcosystemManager()

    def shutdown(self):
        self.status = "STOPPED"
        return {"name": self.NAME, "status": self.status}


def get_manager():
    return BackendFoundationManager()
