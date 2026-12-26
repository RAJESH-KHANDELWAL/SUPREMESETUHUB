"""Backend REDATABASE Foundation contract manager."""
from pathlib import Path
import json


class RedatabaseFoundationManager:
    NAME = "BACKEND REDATABASE FOUNDATION"
    VERSION = "1.1.0"
    COMPONENT_KEY = "redatabase"
    ROOT_CONTRACT = "foundation/global_ecosystem/global_foundation_ecosystem/redatabase/module.json"

    def __init__(self):
        self.domain_root = Path(__file__).resolve().parent
        self.repository_root = self._find_repository_root()

    def _find_repository_root(self):
        for parent in self.domain_root.parents:
            if (parent / self.ROOT_CONTRACT).is_file():
                return parent
        raise RuntimeError("Repository root for Backend REDATABASE could not be located")

    @staticmethod
    def _manifest_valid(manifest, *, layer, scope):
        safety = manifest.get("safety")
        return (
            manifest.get("module_id") == "redatabase"
            and manifest.get("layer") == layer
            and manifest.get("scope") == scope
            and bool(manifest.get("responsibilities"))
            and bool(manifest.get("ownership_rules"))
            and isinstance(safety, dict)
            and safety.get("secrets_in_repository") is False
            and safety.get("privileged_operations_require_authorization") is True
            and safety.get("destructive_operations_require_explicit_approval") is True
        )

    def contract(self):
        try:
            backend = json.loads((self.domain_root / "module.json").read_text(encoding="utf-8"))
            root = json.loads((self.repository_root / self.ROOT_CONTRACT).read_text(encoding="utf-8"))
            backend_valid = (
                self._manifest_valid(backend, layer="backend_foundation", scope="backend")
                and backend.get("root_contract") == self.ROOT_CONTRACT
            )
            root_valid = self._manifest_valid(root, layer="global_foundation", scope="global")
        except (OSError, json.JSONDecodeError):
            backend, backend_valid, root_valid = {}, False, False
        return {
            "component_key": self.COMPONENT_KEY,
            "backend_manifest_valid": backend_valid,
            "root_contract_valid": root_valid,
            "root_contract": self.ROOT_CONTRACT,
            "responsibilities": backend.get("responsibilities", []),
            "ownership_rules": backend.get("ownership_rules", []),
            "service_operations_enabled": False,
        }

    def status(self):
        contract = self.contract()
        valid = contract["backend_manifest_valid"] and contract["root_contract_valid"]
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED" if valid else "INCOMPLETE",
            "implementation_status": "CONTRACT_AND_INTEGRATION_SCAFFOLD",
            "implementation_ready": False,
            "service_operations_enabled": False,
            "contract": contract,
        }


def get_manager():
    return RedatabaseFoundationManager()
