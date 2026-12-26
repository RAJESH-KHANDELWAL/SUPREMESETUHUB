"""Backend RESTORAGE foundation contract validator."""
import json
from pathlib import Path

NAME = "BACKEND RESTORAGE FOUNDATION"
VERSION = "1.1.0"
BACKEND_MANIFEST = Path(__file__).with_name("module.json")
ROOT = Path(__file__).resolve().parents[5]
ROOT_MANIFEST = ROOT / "foundation/global_ecosystem/global_foundation_ecosystem/restorage/module.json"
EXPECTED_ROOT_CONTRACT = "foundation/global_ecosystem/global_foundation_ecosystem/restorage/module.json"
REQUIRED_SAFETY = {
    "secrets_in_repository": False,
    "privileged_operations_require_authorization": True,
    "destructive_operations_require_explicit_approval": True,
}

class RestorageFoundationManager:
    NAME = NAME
    VERSION = VERSION
    COMPONENT_KEY = "restorage"

    @staticmethod
    def _validate_manifest(path, expected_layer, expected_scope, require_root_contract=False):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            safety = data.get("safety")
            valid = (
                data.get("module_id") == "restorage"
                and data.get("layer") == expected_layer
                and data.get("scope") == expected_scope
                and isinstance(data.get("responsibilities"), list)
                and bool(data["responsibilities"])
                and isinstance(data.get("ownership_rules"), list)
                and bool(data["ownership_rules"])
                and isinstance(safety, dict)
                and all(safety.get(key) is value for key, value in REQUIRED_SAFETY.items())
            )
            if require_root_contract:
                valid = valid and data.get("root_contract") == EXPECTED_ROOT_CONTRACT
            return {"valid": bool(valid), "module_version": data.get("module_version"), "path": str(path)}
        except (OSError, json.JSONDecodeError, TypeError):
            return {"valid": False, "path": str(path)}

    def contract(self):
        backend = self._validate_manifest(BACKEND_MANIFEST, "backend_foundation", "backend", True)
        root = self._validate_manifest(ROOT_MANIFEST, "global_foundation", "global")
        valid = backend["valid"] and root["valid"]
        return {
            "layer": "backend",
            "component_key": self.COMPONENT_KEY,
            "backend_manifest_valid": backend["valid"],
            "root_manifest_valid": root["valid"],
            "implementation_ready": False,
            "service_operations_enabled": False,
            "status": "CONTRACT_VALIDATED" if valid else "INCOMPLETE",
            "manifests": {"backend": backend, "root": root},
        }

    def status(self):
        contract = self.contract()
        return {"name": self.NAME, "version": self.VERSION, "status": contract["status"], "contract": contract}

def get_manager():
    return RestorageFoundationManager()
