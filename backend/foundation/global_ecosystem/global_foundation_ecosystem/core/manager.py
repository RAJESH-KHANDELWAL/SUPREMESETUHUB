"""Backend Core domain manager.

Validates Backend Core against the Root Foundation and Infrastructure
contracts. This manager reports contract state only; it does not perform
privileged or destructive implementation operations.
"""
from pathlib import Path
import json


class CoreFoundationManager:
    NAME = "BACKEND CORE FOUNDATION"
    VERSION = "1.2.0"
    COMPONENT_KEY = "core"
    ROOT_RELATIVE = Path(
        "foundation/global_ecosystem/global_foundation_ecosystem/core/module.json"
    )
    BACKEND_RELATIVE = Path(
        "backend/foundation/global_ecosystem/global_foundation_ecosystem/core/module.json"
    )
    INFRASTRUCTURE_RELATIVE = Path(
        "infrastructure/global_ecosystem/global_infrastructure_ecosystem/core/module.json"
    )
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
            if (parent / self.ROOT_RELATIVE).is_file():
                return parent
        return None

    @staticmethod
    def _read_manifest(path):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, UnicodeError, json.JSONDecodeError):
            return {}
        return data if isinstance(data, dict) else {}

    @classmethod
    def _has_valid_safety(cls, manifest):
        return manifest.get("safety") == cls.EXPECTED_SAFETY

    def contract(self):
        paths = {
            "root": self.repository_root / self.ROOT_RELATIVE
            if self.repository_root else None,
            "backend": self.repository_root / self.BACKEND_RELATIVE
            if self.repository_root else self.domain_root / "module.json",
            "infrastructure": self.repository_root / self.INFRASTRUCTURE_RELATIVE
            if self.repository_root else None,
        }
        manifests = {
            key: self._read_manifest(path) if path is not None else {}
            for key, path in paths.items()
        }
        root = manifests["root"]
        backend = manifests["backend"]
        infrastructure = manifests["infrastructure"]

        root_valid = (
            root.get("module_id") == self.COMPONENT_KEY
            and root.get("layer") == "global_foundation"
            and root.get("scope") == "global"
            and root.get("counterpart") == self.INFRASTRUCTURE_RELATIVE.as_posix()
            and bool(root.get("responsibilities"))
            and bool(root.get("ownership_rules"))
            and self._has_valid_safety(root)
        )
        backend_valid = (
            backend.get("module_id") == self.COMPONENT_KEY
            and backend.get("layer") == "backend_foundation"
            and backend.get("scope") == "backend"
            and backend.get("root_contract") == self.ROOT_RELATIVE.as_posix()
            and bool(backend.get("responsibilities"))
            and bool(backend.get("ownership_rules"))
            and self._has_valid_safety(backend)
        )
        infrastructure_valid = (
            infrastructure.get("module_id") == self.COMPONENT_KEY
            and infrastructure.get("layer") == "global_infrastructure"
            and infrastructure.get("scope") == "global"
            and infrastructure.get("counterpart") == self.ROOT_RELATIVE.as_posix()
            and bool(infrastructure.get("responsibilities"))
            and bool(infrastructure.get("ownership_rules"))
            and self._has_valid_safety(infrastructure)
        )
        all_valid = root_valid and backend_valid and infrastructure_valid

        return {
            "component_key": self.COMPONENT_KEY,
            "repository_root_found": self.repository_root is not None,
            "root_manifest": str(paths["root"]) if paths["root"] else None,
            "backend_manifest": str(paths["backend"]) if paths["backend"] else None,
            "infrastructure_manifest": (
                str(paths["infrastructure"]) if paths["infrastructure"] else None
            ),
            "root_manifest_valid": root_valid,
            "backend_manifest_valid": backend_valid,
            "infrastructure_manifest_valid": infrastructure_valid,
            "contract_valid": all_valid,
            "responsibilities": backend.get("responsibilities", []),
            "ownership_rules": backend.get("ownership_rules", []),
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
    return CoreFoundationManager()
