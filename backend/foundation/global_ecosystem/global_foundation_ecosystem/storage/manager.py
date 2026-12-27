"""Backend Storage domain contract manager."""
from pathlib import Path
import json


class StorageFoundationManager:
    NAME = "BACKEND STORAGE FOUNDATION"
    VERSION = "1.2.0"
    COMPONENT_KEY = "storage"
    ROOT_CONTRACT = "foundation/global_ecosystem/global_foundation_ecosystem/storage/module.json"
    BACKEND_MANIFEST = "backend/foundation/global_ecosystem/global_foundation_ecosystem/storage/module.json"
    INFRASTRUCTURE_MANIFEST = "infrastructure/global_ecosystem/global_infrastructure_ecosystem/storage/module.json"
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
            value = json.loads(path.read_text(encoding="utf-8"))
            return value if isinstance(value, dict) else {}
        except (OSError, UnicodeError, json.JSONDecodeError):
            return {}

    @classmethod
    def _valid_safety(cls, manifest):
        safety = manifest.get("safety")
        return isinstance(safety, dict) and all(
            safety.get(key) is expected
            for key, expected in cls.REQUIRED_SAFETY.items()
        )

    def contract(self):
        root = backend = infrastructure = {}
        if self.repository_root is not None:
            root = self._read_manifest(self.repository_root / self.ROOT_CONTRACT)
            backend = self._read_manifest(self.repository_root / self.BACKEND_MANIFEST)
            infrastructure = self._read_manifest(self.repository_root / self.INFRASTRUCTURE_MANIFEST)

        root_valid = (
            root.get("module_id") == self.COMPONENT_KEY
            and root.get("layer") == "global_foundation"
            and root.get("scope") == "global"
            and root.get("counterpart") == self.INFRASTRUCTURE_MANIFEST
            and bool(root.get("responsibilities"))
            and bool(root.get("ownership_rules"))
            and self._valid_safety(root)
        )
        backend_valid = (
            backend.get("module_id") == self.COMPONENT_KEY
            and backend.get("layer") == "backend_foundation"
            and backend.get("scope") == "backend"
            and backend.get("root_contract") == self.ROOT_CONTRACT
            and backend.get("counterpart") == self.INFRASTRUCTURE_MANIFEST
            and bool(backend.get("responsibilities"))
            and bool(backend.get("ownership_rules"))
            and self._valid_safety(backend)
        )
        infrastructure_valid = (
            infrastructure.get("module_id") == self.COMPONENT_KEY
            and infrastructure.get("layer") == "global_infrastructure"
            and infrastructure.get("scope") == "global"
            and infrastructure.get("counterpart") == self.ROOT_CONTRACT
            and bool(infrastructure.get("responsibilities"))
            and bool(infrastructure.get("ownership_rules"))
            and self._valid_safety(infrastructure)
        )
        return {
            "component_key": self.COMPONENT_KEY,
            "backend_manifest_valid": backend_valid,
            "root_contract_valid": root_valid,
            "infrastructure_counterpart_valid": infrastructure_valid,
            "root_contract": self.ROOT_CONTRACT,
            "responsibilities": backend.get("responsibilities", []),
            "ownership_rules": backend.get("ownership_rules", []),
            "implementation_operations_enabled": False,
        }

    def status(self):
        contract = self.contract()
        valid = (
            contract["backend_manifest_valid"]
            and contract["root_contract_valid"]
            and contract["infrastructure_counterpart_valid"]
        )
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED" if valid else "INCOMPLETE",
            "implementation_status": "CONTRACT_AND_INTEGRATION_SCAFFOLD",
            "contract": contract,
        }


def get_manager():
    return StorageFoundationManager()
