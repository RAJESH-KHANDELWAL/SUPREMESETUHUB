"""Backend Recovery Global Foundation Ecosystem manager."""
from pathlib import Path
import json


class BackendRecoveryGlobalFoundationEcosystemManager:
    NAME = "BACKEND RECOVERY GLOBAL FOUNDATION ECOSYSTEM"
    VERSION = "1.2.0"
    COMPONENT = "recovery"
    ROOT_CONTRACT = "foundation/global_ecosystem/global_foundation_ecosystem/recovery/module.json"
    BACKEND_MANIFEST = "backend/foundation/global_ecosystem/global_foundation_ecosystem/recovery/module.json"

    def __init__(self):
        self.package_root = Path(__file__).resolve().parent
        self.repository_root = self._find_repository_root()

    def _find_repository_root(self):
        for parent in self.package_root.parents:
            if (parent / self.ROOT_CONTRACT).is_file():
                return parent
        raise RuntimeError("Repository root for Backend Recovery Ecosystem could not be located")

    @staticmethod
    def _manifest_valid(manifest, *, layer, scope):
        safety = manifest.get("safety")
        return (
            manifest.get("module_id") == "recovery"
            and manifest.get("layer") == layer
            and manifest.get("scope") == scope
            and bool(manifest.get("responsibilities"))
            and bool(manifest.get("ownership_rules"))
            and isinstance(safety, dict)
            and safety.get("secrets_in_repository") is False
            and safety.get("privileged_operations_require_authorization") is True
            and safety.get("destructive_operations_require_explicit_approval") is True
        )

    def status(self):
        backend_path = self.repository_root / self.BACKEND_MANIFEST
        root_path = self.repository_root / self.ROOT_CONTRACT
        try:
            backend = json.loads(backend_path.read_text(encoding="utf-8"))
            root = json.loads(root_path.read_text(encoding="utf-8"))
            backend_valid = (
                self._manifest_valid(backend, layer="backend_foundation", scope="backend")
                and backend.get("root_contract") == self.ROOT_CONTRACT
            )
            root_valid = self._manifest_valid(root, layer="global_foundation", scope="global")
        except (OSError, json.JSONDecodeError):
            backend_valid = root_valid = False
        valid = backend_valid and root_valid
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED" if valid else "INCOMPLETE",
            "layer": "backend",
            "component": self.COMPONENT,
            "backend_manifest_valid": backend_valid,
            "root_contract_valid": root_valid,
            "implementation_operations_enabled": False,
            "implementation_ready": False,
            "implementation_status": "CONTRACT_AND_INTEGRATION_SCAFFOLD",
            "root_contract": self.ROOT_CONTRACT,
        }


def get_manager():
    return BackendRecoveryGlobalFoundationEcosystemManager()
