"""Backend History adapter and Root contract validator."""
from pathlib import Path
import json


class HistoryFoundationManager:
    NAME = "HISTORY FOUNDATION"
    VERSION = "1.1.0"
    COMPONENT_KEY = "history"

    def __init__(self):
        self.repository_root = Path(__file__).resolve().parents[5]
        self.module_path = Path(__file__).resolve().parent
        self.backend_manifest_path = self.module_path / "module.json"
        self.root_manifest_path = (
            self.repository_root / "foundation" / "global_ecosystem"
            / "global_foundation_ecosystem" / self.COMPONENT_KEY / "module.json"
        )

    @staticmethod
    def _load_manifest(path, label):
        if not path.is_file():
            raise FileNotFoundError(f"{label} not found: {path}")
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError(f"{label} is not valid JSON: {path}") from exc
        if not isinstance(data, dict):
            raise ValueError(f"{label} must contain a JSON object")
        return data

    def validate_contract(self):
        backend = self._load_manifest(self.backend_manifest_path, "Backend History manifest")
        root = self._load_manifest(self.root_manifest_path, "Root History contract")
        expected_root = (
            "foundation/global_ecosystem/global_foundation_ecosystem/history/module.json"
        )

        if backend.get("module_id") != self.COMPONENT_KEY:
            raise ValueError("Backend History module_id mismatch")
        if backend.get("layer") != "backend_foundation" or backend.get("scope") != "backend":
            raise ValueError("Backend History layer/scope mismatch")
        if backend.get("root_contract") != expected_root:
            raise ValueError("Backend History root_contract path mismatch")
        if root.get("module_id") != self.COMPONENT_KEY:
            raise ValueError("Root History module_id mismatch")
        if root.get("layer") != "global_foundation" or root.get("scope") != "global":
            raise ValueError("Root History layer/scope mismatch")

        for key in ("responsibilities", "ownership_rules"):
            if not isinstance(backend.get(key), list) or not backend[key]:
                raise ValueError(f"Backend History requires non-empty {key}")
            if not isinstance(root.get(key), list) or not root[key]:
                raise ValueError(f"Root History requires non-empty {key}")

        safety = backend.get("safety")
        if not isinstance(safety, dict) or not safety:
            raise ValueError("Backend History requires safety rules")
        if safety.get("privileged_operations_require_authorization") is not True:
            raise ValueError("History privileged operations must require authorization")
        if safety.get("destructive_operations_require_explicit_approval") is not True:
            raise ValueError("History destructive operations must require explicit approval")

        return {
            "module_id": self.COMPONENT_KEY,
            "backend_contract_valid": True,
            "root_contract_valid": True,
            "responsibilities_valid": True,
            "ownership_rules_valid": True,
            "safety_rules_valid": True,
            "implementation_status": backend.get("implementation_status", "unspecified"),
        }

    def contract(self):
        return {
            "layer": "BACKEND_FOUNDATION",
            "component_key": self.COMPONENT_KEY,
            "scope": "historical records, append-only event contracts and history retrieval",
            "service_operations_enabled": False,
        }

    def status(self):
        validation = self.validate_contract()
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED",
            "contract": self.contract(),
            "validation": validation,
            "implementation_ready": False,
            "service_operations_enabled": False,
        }


def get_manager():
    return HistoryFoundationManager()
