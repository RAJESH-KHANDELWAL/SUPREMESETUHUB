"""Backend Rebackup foundation contract validator."""
import json
from pathlib import Path


class RebackupFoundationManager:
    """Validate Backend rebackup adapters against the canonical Root contract."""

    NAME = "REBACKUP FOUNDATION"
    VERSION = "1.2.0"
    COMPONENT_KEY = "rebackup"
    ROOT_CONTRACT = "foundation/global_ecosystem/global_foundation_ecosystem/rebackup/module.json"

    def __init__(self):
        self.repository_root = Path(__file__).resolve().parents[5]
        self.backend_manifest = self.repository_root / "backend/foundation/global_ecosystem/global_foundation_ecosystem/rebackup/module.json"
        self.root_manifest = self.repository_root / self.ROOT_CONTRACT

    @staticmethod
    def _read_manifest(path):
        """Return a manifest object, or None when missing, unreadable, or invalid."""
        try:
            manifest = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError, UnicodeDecodeError):
            return None
        return manifest if isinstance(manifest, dict) else None

    @staticmethod
    def _valid_safety(manifest):
        safety = manifest.get("safety") if isinstance(manifest, dict) else None
        return (
            isinstance(safety, dict)
            and safety.get("secrets_in_repository") is False
            and safety.get("privileged_operations_require_authorization") is True
            and safety.get("destructive_operations_require_explicit_approval") is True
        )

    def contract(self):
        backend = self._read_manifest(self.backend_manifest)
        root = self._read_manifest(self.root_manifest)
        backend = backend or {}
        root = root or {}
        checks = {
            "backend_manifest_exists_and_valid": bool(backend),
            "root_manifest_exists_and_valid": bool(root),
            "backend_module_id": backend.get("module_id") == self.COMPONENT_KEY,
            "backend_layer": backend.get("layer") == "backend_foundation",
            "backend_scope": backend.get("scope") == "backend",
            "backend_root_contract": backend.get("root_contract") == self.ROOT_CONTRACT,
            "backend_responsibilities": isinstance(backend.get("responsibilities"), list) and bool(backend["responsibilities"]),
            "backend_ownership_rules": isinstance(backend.get("ownership_rules"), list) and bool(backend["ownership_rules"]),
            "backend_safety": self._valid_safety(backend),
            "root_module_id": root.get("module_id") == self.COMPONENT_KEY,
            "root_layer": root.get("layer") == "global_foundation",
            "root_scope": root.get("scope") == "global",
            "root_responsibilities": isinstance(root.get("responsibilities"), list) and bool(root["responsibilities"]),
            "root_ownership_rules": isinstance(root.get("ownership_rules"), list) and bool(root["ownership_rules"]),
            "root_safety": self._valid_safety(root),
        }
        return {
            "module_id": self.COMPONENT_KEY,
            "backend_manifest": "backend/foundation/global_ecosystem/global_foundation_ecosystem/rebackup/module.json",
            "root_contract": self.ROOT_CONTRACT,
            "checks": checks,
            "contract_valid": all(checks.values()),
            "responsibilities": (
                "backup_integrity_failure_criteria",
                "repair_eligibility",
                "manifest_reconciliation",
                "backup_chain_consistency",
                "approval_and_evidence_for_repair",
            ),
            "routine_backup_creation_owned_by": "backup",
            "full_environment_restoration_owned_by": "recovery",
            "repair_operations_enabled": False,
        }

    def status(self):
        contract = self.contract()
        valid = contract["contract_valid"]
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED" if valid else "INCOMPLETE",
            "contract": contract,
            "implementation_ready": False,
            "service_operations_enabled": False,
        }


def get_manager():
    return RebackupFoundationManager()
