"""Backend Identity domain contract manager."""
from pathlib import Path
import json


class IdentityFoundationManager:
    NAME = "BACKEND IDENTITY FOUNDATION"
    VERSION = "1.2.0"
    COMPONENT_KEY = "identity"
    ROOT_CONTRACT = "foundation/global_ecosystem/global_foundation_ecosystem/identity/module.json"
    EXPECTED_SAFETY = {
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
            data = json.loads(path.read_text(encoding="utf-8"))
            return data if isinstance(data, dict) else {}
        except (OSError, UnicodeError, json.JSONDecodeError):
            return {}

    @classmethod
    def _valid_common_contract(cls, manifest):
        return (
            manifest.get("module_id") == cls.COMPONENT_KEY
            and isinstance(manifest.get("responsibilities"), list)
            and bool(manifest["responsibilities"])
            and isinstance(manifest.get("ownership_rules"), list)
            and bool(manifest["ownership_rules"])
            and manifest.get("safety") == cls.EXPECTED_SAFETY
        )

    def contract(self):
        backend = self._read_manifest(self.domain_root / "module.json")
        root = self._read_manifest(self.repository_root / self.ROOT_CONTRACT) if self.repository_root else {}
        backend_valid = (
            self._valid_common_contract(backend)
            and backend.get("layer") == "backend_foundation"
            and backend.get("scope") == "backend"
            and backend.get("root_contract") == self.ROOT_CONTRACT
        )
        root_valid = (
            self._valid_common_contract(root)
            and root.get("layer") == "global_foundation"
            and root.get("scope") == "global"
            and root.get("counterpart") == "infrastructure/global_ecosystem/global_infrastructure_ecosystem/identity/module.json"
        )
        return {
            "component_key": self.COMPONENT_KEY,
            "backend_manifest_valid": backend_valid,
            "root_contract_valid": root_valid,
            "repository_root_found": self.repository_root is not None,
            "root_contract": self.ROOT_CONTRACT,
            "responsibilities": backend.get("responsibilities", []),
            "ownership_rules": backend.get("ownership_rules", []),
            "implementation_operations_enabled": False,
        }

    def status(self):
        contract = self.contract()
        valid = contract["backend_manifest_valid"] and contract["root_contract_valid"]
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED" if valid else "INCOMPLETE",
            "implementation_status": "CONTRACT_AND_INTEGRATION_SCAFFOLD",
            "contract": contract,
        }


def get_manager():
    return IdentityFoundationManager()
