"""Backend Dependencies domain contract manager."""
from pathlib import Path
import json


class DependenciesFoundationManager:
    NAME = "BACKEND DEPENDENCIES FOUNDATION"
    VERSION = "1.1.0"
    COMPONENT_KEY = "dependencies"

    def __init__(self):
        self.domain_root = Path(__file__).resolve().parent
        self.repository_root = self._find_repository_root()

    def _find_repository_root(self):
        for parent in self.domain_root.parents:
            if (parent / "foundation/global_ecosystem/global_foundation_ecosystem/dependencies/module.json").is_file():
                return parent
        raise RuntimeError("Repository root for Backend Dependencies could not be located")

    def contract(self):
        backend_path = self.domain_root / "module.json"
        root_path = self.repository_root / "foundation/global_ecosystem/global_foundation_ecosystem/dependencies/module.json"
        try:
            backend = json.loads(backend_path.read_text(encoding="utf-8"))
            root = json.loads(root_path.read_text(encoding="utf-8"))
            valid = (
                backend.get("module_id") == self.COMPONENT_KEY
                and backend.get("layer") == "backend_foundation"
                and backend.get("scope") == "backend"
                and backend.get("root_contract") == "foundation/global_ecosystem/global_foundation_ecosystem/dependencies/module.json"
                and root.get("module_id") == self.COMPONENT_KEY
                and bool(backend.get("responsibilities"))
                and bool(backend.get("ownership_rules"))
                and isinstance(backend.get("safety"), dict)
            )
        except (OSError, json.JSONDecodeError):
            backend, root, valid = {}, {}, False
        return {
            "component_key": self.COMPONENT_KEY,
            "backend_manifest_valid": valid,
            "root_contract_valid": root.get("module_id") == self.COMPONENT_KEY,
            "root_contract": "foundation/global_ecosystem/global_foundation_ecosystem/dependencies/module.json",
            "responsibilities": backend.get("responsibilities", []),
            "ownership_rules": backend.get("ownership_rules", []),
            "implementation_operations_enabled": False,
        }

    def status(self):
        contract = self.contract()
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED" if contract["backend_manifest_valid"] else "INCOMPLETE",
            "implementation_status": "CONTRACT_AND_INTEGRATION_SCAFFOLD",
            "contract": contract,
        }


def get_manager():
    return DependenciesFoundationManager()
