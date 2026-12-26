"""Backend Core domain manager.

Validates Backend Core ownership against the canonical Root contract.
This is a contract/integration manager; it does not claim to implement
all Root Core services or enable privileged operations.
"""
from pathlib import Path
import json


class CoreFoundationManager:
    NAME = "BACKEND CORE FOUNDATION"
    VERSION = "1.1.0"
    COMPONENT_KEY = "core"

    def __init__(self):
        self.domain_root = Path(__file__).resolve().parent
        self.repository_root = self._find_repository_root()

    def _find_repository_root(self):
        for parent in self.domain_root.parents:
            if (
                (parent / "foundation/global_ecosystem/global_foundation_ecosystem/core/module.json").is_file()
                and (parent / "backend/foundation/architecture_contract.json").is_file()
            ):
                return parent
        raise RuntimeError("Repository root for Backend Core could not be located")

    def contract(self):
        backend_manifest_path = self.domain_root / "module.json"
        root_manifest_path = (
            self.repository_root
            / "foundation/global_ecosystem/global_foundation_ecosystem/core/module.json"
        )
        try:
            backend_manifest = json.loads(backend_manifest_path.read_text(encoding="utf-8"))
            root_manifest = json.loads(root_manifest_path.read_text(encoding="utf-8"))
            valid = (
                backend_manifest.get("module_id") == self.COMPONENT_KEY
                and backend_manifest.get("layer") == "backend_foundation"
                and backend_manifest.get("scope") == "backend"
                and backend_manifest.get("root_contract")
                == "foundation/global_ecosystem/global_foundation_ecosystem/core/module.json"
                and root_manifest.get("module_id") == self.COMPONENT_KEY
                and bool(backend_manifest.get("responsibilities"))
                and bool(backend_manifest.get("ownership_rules"))
                and isinstance(backend_manifest.get("safety"), dict)
            )
        except (OSError, json.JSONDecodeError):
            backend_manifest = {}
            root_manifest = {}
            valid = False

        return {
            "component_key": self.COMPONENT_KEY,
            "backend_manifest": str(backend_manifest_path),
            "root_manifest": str(root_manifest_path),
            "backend_manifest_valid": valid,
            "root_contract_valid": root_manifest.get("module_id") == self.COMPONENT_KEY,
            "responsibilities": backend_manifest.get("responsibilities", []),
            "ownership_rules": backend_manifest.get("ownership_rules", []),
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
    return CoreFoundationManager()
