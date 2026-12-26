"""Backend Foundation contract validator for RERECOVERY."""
import json
from pathlib import Path


class RerecoveryFoundationManager:
    NAME = "RERECOVERY FOUNDATION"
    VERSION = "1.1.0"
    COMPONENT_KEY = "rerecovery"
    SCOPE = "recovery retry orchestration and post-recovery verification"
    ROOT = Path(__file__).resolve().parents[5]
    BACKEND_MANIFEST = Path(__file__).with_name("module.json")
    ROOT_MANIFEST = ROOT / "foundation/global_ecosystem/global_foundation_ecosystem/rerecovery/module.json"
    ROOT_CONTRACT = "foundation/global_ecosystem/global_foundation_ecosystem/rerecovery/module.json"
    REQUIRED_SAFETY = {
        "secrets_in_repository": False,
        "privileged_operations_require_authorization": True,
        "destructive_operations_require_explicit_approval": True,
    }

    @classmethod
    def _validate_manifest(cls, path, expected_layer, expected_scope):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return False
        safety = data.get("safety")
        return all((
            data.get("module_id") == cls.COMPONENT_KEY,
            data.get("layer") == expected_layer,
            data.get("scope") == expected_scope,
            bool(data.get("responsibilities")),
            bool(data.get("ownership_rules")),
            isinstance(safety, dict),
            all(safety.get(key) is value for key, value in cls.REQUIRED_SAFETY.items()),
        ))

    def contract(self):
        backend_valid = self._validate_manifest(self.BACKEND_MANIFEST, "backend_foundation", "backend")
        root_valid = self._validate_manifest(self.ROOT_MANIFEST, "global_foundation", "global")
        try:
            backend_data = json.loads(self.BACKEND_MANIFEST.read_text(encoding="utf-8"))
            root_link_valid = backend_data.get("root_contract") == self.ROOT_CONTRACT and self.ROOT_MANIFEST.is_file()
        except (OSError, json.JSONDecodeError):
            root_link_valid = False
        return {
            "layer": "BACKEND_FOUNDATION",
            "component_key": self.COMPONENT_KEY,
            "scope": self.SCOPE,
            "backend_manifest_valid": backend_valid,
            "root_manifest_valid": root_valid,
            "root_contract_valid": root_link_valid and root_valid,
            "service_operations_enabled": False,
        }

    def status(self):
        contract = self.contract()
        valid = contract["backend_manifest_valid"] and contract["root_contract_valid"]
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED" if valid else "INCOMPLETE",
            "contract": contract,
            "implementation_ready": False,
            "service_operations_enabled": False,
        }


def get_manager():
    return RerecoveryFoundationManager()
