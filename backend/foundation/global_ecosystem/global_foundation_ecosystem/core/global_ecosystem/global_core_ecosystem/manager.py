"""Backend Core Global Foundation Ecosystem contract manager."""
from pathlib import Path
import json


class BackendCoreGlobalFoundationEcosystemManager:
    NAME = "BACKEND CORE GLOBAL FOUNDATION ECOSYSTEM"
    VERSION = "1.2.0"
    COMPONENT = "core"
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
        self.package_root = Path(__file__).resolve().parent
        self.domain_root = self.package_root.parents[1]
        self.repository_root = self._find_repository_root()

    def _find_repository_root(self):
        for parent in self.package_root.parents:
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
    def _valid_safety(cls, manifest):
        return manifest.get("safety") == cls.EXPECTED_SAFETY

    def status(self):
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
            root.get("module_id") == self.COMPONENT
            and root.get("layer") == "global_foundation"
            and root.get("scope") == "global"
            and root.get("counterpart") == self.INFRASTRUCTURE_RELATIVE.as_posix()
            and bool(root.get("responsibilities"))
            and bool(root.get("ownership_rules"))
            and self._valid_safety(root)
        )
        backend_valid = (
            backend.get("module_id") == self.COMPONENT
            and backend.get("layer") == "backend_foundation"
            and backend.get("scope") == "backend"
            and backend.get("root_contract") == self.ROOT_RELATIVE.as_posix()
            and bool(backend.get("responsibilities"))
            and bool(backend.get("ownership_rules"))
            and self._valid_safety(backend)
        )
        infrastructure_valid = (
            infrastructure.get("module_id") == self.COMPONENT
            and infrastructure.get("layer") == "global_infrastructure"
            and infrastructure.get("scope") == "global"
            and infrastructure.get("counterpart") == self.ROOT_RELATIVE.as_posix()
            and bool(infrastructure.get("responsibilities"))
            and bool(infrastructure.get("ownership_rules"))
            and self._valid_safety(infrastructure)
        )
        valid = root_valid and backend_valid and infrastructure_valid

        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED" if valid else "INCOMPLETE",
            "layer": "backend",
            "component": self.COMPONENT,
            "root_manifest_valid": root_valid,
            "backend_manifest_valid": backend_valid,
            "infrastructure_manifest_valid": infrastructure_valid,
            "implementation_operations_enabled": False,
            "implementation_status": "CONTRACT_AND_INTEGRATION_SCAFFOLD",
            "root_contract": str(paths["root"]) if paths["root"] else None,
        }


def get_manager():
    return BackendCoreGlobalFoundationEcosystemManager()
