"""Backend SYNC foundation contract validator."""
import json
from pathlib import Path

NAME = "BACKEND SYNC FOUNDATION"
VERSION = "1.2.0"
COMPONENT_KEY = "sync"
ROOT_CONTRACT = "foundation/global_ecosystem/global_foundation_ecosystem/sync/module.json"
REQUIRED_SAFETY = {
    "secrets_in_repository": False,
    "privileged_operations_require_authorization": True,
    "destructive_operations_require_explicit_approval": True,
}

class SyncFoundationManager:
    NAME = NAME
    VERSION = VERSION
    COMPONENT_KEY = COMPONENT_KEY

    def __init__(self):
        self.domain_root = Path(__file__).resolve().parent
        self.repository_root = self._find_repository_root()

    def _find_repository_root(self):
        for parent in self.domain_root.parents:
            if (parent / ROOT_CONTRACT).is_file():
                return parent
        raise RuntimeError("Repository root for Backend SYNC could not be located")

    @staticmethod
    def _validate(path, layer, scope, require_root_contract=False):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            safety = data.get("safety")
            valid = (
                data.get("module_id") == COMPONENT_KEY
                and data.get("layer") == layer
                and data.get("scope") == scope
                and isinstance(data.get("responsibilities"), list) and bool(data["responsibilities"])
                and isinstance(data.get("ownership_rules"), list) and bool(data["ownership_rules"])
                and isinstance(safety, dict)
                and all(safety.get(key) is value for key, value in REQUIRED_SAFETY.items())
            )
            if require_root_contract:
                valid = valid and data.get("root_contract") == ROOT_CONTRACT
            return {"valid": bool(valid), "module_version": data.get("module_version"), "path": str(path)}
        except (OSError, json.JSONDecodeError, TypeError):
            return {"valid": False, "path": str(path)}

    def contract(self):
        backend = self._validate(self.domain_root / "module.json", "backend_foundation", "backend", True)
        root = self._validate(self.repository_root / ROOT_CONTRACT, "global_foundation", "global")
        valid = backend["valid"] and root["valid"]
        return {
            "component_key": self.COMPONENT_KEY,
            "backend_manifest_valid": backend["valid"],
            "root_contract_valid": root["valid"],
            "manifests": {"backend": backend, "root": root},
            "implementation_ready": False,
            "implementation_operations_enabled": False,
            "status": "CONTRACT_VALIDATED" if valid else "INCOMPLETE",
        }

    def status(self):
        contract = self.contract()
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": contract["status"],
            "implementation_status": "CONTRACT_AND_INTEGRATION_SCAFFOLD",
            "contract": contract,
        }

def get_manager():
    return SyncFoundationManager()
