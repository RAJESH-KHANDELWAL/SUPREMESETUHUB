"""Backend Infrastructure Database contract manager."""
from __future__ import annotations

import json
from pathlib import Path


class DatabaseInfrastructureManager:
    NAME = "BACKEND DATABASE INFRASTRUCTURE"
    VERSION = "1.0.0"
    COMPONENT_KEY = "database"
    ROOT_CONTRACT = (
        "infrastructure/global_ecosystem/"
        "global_infrastructure_ecosystem/database/module.json"
    )
    COUNTERPART = "foundation/global_ecosystem/global_foundation_ecosystem/database/module.json"

    def __init__(self) -> None:
        self.domain_root = Path(__file__).resolve().parent
        self.repository_root = self._find_repository_root()

    def _find_repository_root(self) -> Path:
        for parent in self.domain_root.parents:
            if (parent / self.ROOT_CONTRACT).is_file():
                return parent
        raise RuntimeError(
            "Repository root for Backend Infrastructure Database could not be located"
        )

    def contract(self) -> dict:
        backend_path = self.domain_root / "module.json"
        root_path = self.repository_root / self.ROOT_CONTRACT
        counterpart_path = self.repository_root / self.COUNTERPART
        try:
            backend = json.loads(backend_path.read_text(encoding="utf-8"))
            root = json.loads(root_path.read_text(encoding="utf-8"))
            counterpart_exists = counterpart_path.is_file()
            root_valid = (
                root.get("module_id") == self.COMPONENT_KEY
                and root.get("layer") == "global_infrastructure"
                and root.get("scope") == "global"
                and bool(root.get("responsibilities"))
                and bool(root.get("ownership_rules"))
                and isinstance(root.get("safety"), dict)
            )
            backend_valid = (
                backend.get("module_id") == self.COMPONENT_KEY
                and backend.get("layer") == "backend_infrastructure"
                and backend.get("scope") == "backend"
                and backend.get("root_contract") == self.ROOT_CONTRACT
                and backend.get("counterpart") == self.COUNTERPART
                and bool(backend.get("responsibilities"))
                and bool(backend.get("ownership_rules"))
                and isinstance(backend.get("safety"), dict)
                and counterpart_exists
            )
            valid = backend_valid and root_valid
        except (OSError, json.JSONDecodeError):
            backend, root, valid, root_valid, counterpart_exists = {}, {}, False, False, False

        return {
            "component_key": self.COMPONENT_KEY,
            "backend_manifest_valid": valid,
            "root_contract_valid": root_valid,
            "counterpart_manifest_exists": counterpart_exists,
            "root_contract": self.ROOT_CONTRACT,
            "responsibilities": backend.get("responsibilities", []),
            "ownership_rules": backend.get("ownership_rules", []),
            "implementation_operations_enabled": False,
        }

    def status(self) -> dict:
        contract = self.contract()
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": (
                "CONTRACT_VALIDATED"
                if contract["backend_manifest_valid"]
                else "INCOMPLETE"
            ),
            "implementation_status": "READ_ONLY_ADAPTERS_AND_CONTRACT",
            "contract": contract,
        }


def get_manager() -> DatabaseInfrastructureManager:
    return DatabaseInfrastructureManager()
