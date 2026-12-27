"""Backend Security domain contract manager."""
from pathlib import Path
import json


class SecurityFoundationManager:
    NAME = "BACKEND SECURITY FOUNDATION"
    VERSION = "1.2.0"
    COMPONENT_KEY = "security"
    ROOT_CONTRACT = (
        "foundation/global_ecosystem/global_foundation_ecosystem/security/module.json"
    )
    ROOT_COUNTERPART = (
        "infrastructure/global_ecosystem/global_infrastructure_ecosystem/security/module.json"
    )
    REQUIRED_SAFETY = {
        "secrets_in_repository": False,
        "privileged_operations_require_authorization": True,
        "destructive_operations_require_explicit_approval": True,
    }

    def __init__(self):
        self.domain_root = Path(__file__).resolve().parent
        self.repository_root = self._find_repository_root()

    def _find_repository_root(self):
        for parent in self.domain_root.parents:
            if (parent / self.ROOT_CONTRACT).is_file():
                return parent
        return None

    @staticmethod
    def _read_manifest(path):
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError):
            return None

    @staticmethod
    def _has_required_safety(manifest):
        safety = manifest.get("safety")
        return (
            isinstance(safety, dict)
            and all(safety.get(key) is value
                    for key, value in SecurityFoundationManager.REQUIRED_SAFETY.items())
        )

    def contract(self):
        backend_path = self.domain_root / "module.json"
        root_path = (
            self.repository_root / self.ROOT_CONTRACT
            if self.repository_root is not None else self.domain_root / "__missing_root_contract__"
        )
        backend = self._read_manifest(backend_path)
        root = self._read_manifest(root_path)

        backend_valid = bool(
            isinstance(backend, dict)
            and backend.get("module_id") == self.COMPONENT_KEY
            and backend.get("layer") == "backend_foundation"
            and backend.get("scope") == "backend"
            and backend.get("root_contract") == self.ROOT_CONTRACT
            and isinstance(backend.get("responsibilities"), list)
            and bool(backend.get("responsibilities"))
            and isinstance(backend.get("ownership_rules"), list)
            and bool(backend.get("ownership_rules"))
            and self._has_required_safety(backend)
        )
        root_valid = bool(
            isinstance(root, dict)
            and root.get("module_id") == self.COMPONENT_KEY
            and root.get("layer") == "global_foundation"
            and root.get("scope") == "global"
            and root.get("counterpart") == self.ROOT_COUNTERPART
            and isinstance(root.get("responsibilities"), list)
            and bool(root.get("responsibilities"))
            and isinstance(root.get("ownership_rules"), list)
            and bool(root.get("ownership_rules"))
            and self._has_required_safety(root)
        )

        return {
            "component_key": self.COMPONENT_KEY,
            "backend_manifest_valid": backend_valid,
            "root_contract_valid": root_valid,
            "contract_valid": backend_valid and root_valid,
            "root_contract": self.ROOT_CONTRACT,
            "responsibilities": backend.get("responsibilities", []) if backend_valid else [],
            "ownership_rules": backend.get("ownership_rules", []) if backend_valid else [],
            "implementation_operations_enabled": False,
        }

    def status(self):
        contract = self.contract()
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED" if contract["contract_valid"] else "INCOMPLETE",
            "implementation_status": "CONTRACT_AND_INTEGRATION_SCAFFOLD",
            "contract": contract,
        }


def get_manager():
    return SecurityFoundationManager()
