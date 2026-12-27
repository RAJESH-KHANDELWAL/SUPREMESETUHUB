"""Backend Identity Global Foundation Ecosystem manager."""
from pathlib import Path
import json


class BackendIdentityGlobalFoundationEcosystemManager:
    NAME = "BACKEND IDENTITY GLOBAL FOUNDATION ECOSYSTEM"
    VERSION = "1.2.0"
    COMPONENT = "identity"
    ROOT_CONTRACT = "foundation/global_ecosystem/global_foundation_ecosystem/identity/module.json"
    BACKEND_CONTRACT = "backend/foundation/global_ecosystem/global_foundation_ecosystem/identity/module.json"
    INFRASTRUCTURE_CONTRACT = "infrastructure/global_ecosystem/global_infrastructure_ecosystem/identity/module.json"
    EXPECTED_SAFETY = {
        "secrets_in_repository": False,
        "privileged_operations_require_authorization": True,
        "destructive_operations_require_explicit_approval": True,
    }

    def __init__(self):
        self.package_root = Path(__file__).resolve().parent
        self.repository_root = self._find_repository_root()

    def _find_repository_root(self):
        for parent in self.package_root.parents:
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
    def _valid_common(cls, data):
        return (
            data.get("module_id") == cls.COMPONENT
            and isinstance(data.get("responsibilities"), list)
            and bool(data["responsibilities"])
            and isinstance(data.get("ownership_rules"), list)
            and bool(data["ownership_rules"])
            and data.get("safety") == cls.EXPECTED_SAFETY
        )

    def status(self):
        root = self.repository_root
        backend = self._read_manifest(root / self.BACKEND_CONTRACT) if root else {}
        foundation = self._read_manifest(root / self.ROOT_CONTRACT) if root else {}
        infrastructure = self._read_manifest(root / self.INFRASTRUCTURE_CONTRACT) if root else {}
        backend_valid = (
            self._valid_common(backend)
            and backend.get("layer") == "backend_foundation"
            and backend.get("scope") == "backend"
            and backend.get("root_contract") == self.ROOT_CONTRACT
        )
        foundation_valid = (
            self._valid_common(foundation)
            and foundation.get("layer") == "global_foundation"
            and foundation.get("scope") == "global"
            and foundation.get("counterpart") == self.INFRASTRUCTURE_CONTRACT
        )
        infrastructure_valid = (
            self._valid_common(infrastructure)
            and infrastructure.get("layer") == "global_infrastructure"
            and infrastructure.get("scope") == "global"
            and infrastructure.get("counterpart") == self.ROOT_CONTRACT
        )
        valid = backend_valid and foundation_valid and infrastructure_valid
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED" if valid else "INCOMPLETE",
            "layer": "backend",
            "component": self.COMPONENT,
            "repository_root_found": root is not None,
            "backend_manifest_valid": backend_valid,
            "root_contract_valid": foundation_valid,
            "infrastructure_counterpart_valid": infrastructure_valid,
            "implementation_operations_enabled": False,
            "implementation_status": "CONTRACT_AND_INTEGRATION_SCAFFOLD",
            "root_contract": self.ROOT_CONTRACT,
        }


def get_manager():
    return BackendIdentityGlobalFoundationEcosystemManager()
