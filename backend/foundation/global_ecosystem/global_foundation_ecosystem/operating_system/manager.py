"""Backend Operating System foundation contract validator and legacy iOS adapter."""
import json
from pathlib import Path


class OSFoundationManager:
    """Validate the Backend adapter against the canonical Root OS contract."""

    NAME = "OS FOUNDATION"
    VERSION = "1.1.0"
    MODULE_KEY = "operating_system"
    ROOT_CONTRACT = "foundation/global_ecosystem/global_foundation_ecosystem/operating_system/module.json"

    def __init__(self):
        self.repository_root = Path(__file__).resolve().parents[5]
        self.backend_manifest = self.repository_root / "backend/foundation/global_ecosystem/global_foundation_ecosystem/operating_system/module.json"
        self.root_manifest = self.repository_root / self.ROOT_CONTRACT

    @staticmethod
    def _read_manifest(path):
        if not path.is_file():
            raise FileNotFoundError(f"Operating System manifest not found: {path}")
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError(f"Invalid Operating System manifest: {path}") from exc
        if not isinstance(data, dict):
            raise ValueError(f"Operating System manifest must be a JSON object: {path}")
        return data

    @staticmethod
    def _valid_safety(manifest):
        safety = manifest.get("safety")
        return (
            isinstance(safety, dict)
            and safety.get("secrets_in_repository") is False
            and safety.get("privileged_operations_require_authorization") is True
            and safety.get("destructive_operations_require_explicit_approval") is True
        )

    def contract(self):
        backend = self._read_manifest(self.backend_manifest)
        root = self._read_manifest(self.root_manifest)
        checks = {
            "backend_module_id": backend.get("module_id") == self.MODULE_KEY,
            "backend_layer": backend.get("layer") == "backend_foundation",
            "backend_scope": backend.get("scope") == "backend",
            "backend_root_contract": backend.get("root_contract") == self.ROOT_CONTRACT,
            "backend_responsibilities": isinstance(backend.get("responsibilities"), list) and bool(backend["responsibilities"]),
            "backend_ownership_rules": isinstance(backend.get("ownership_rules"), list) and bool(backend["ownership_rules"]),
            "backend_safety": self._valid_safety(backend),
            "root_module_id": root.get("module_id") == self.MODULE_KEY,
            "root_layer": root.get("layer") == "global_foundation",
            "root_scope": root.get("scope") == "global",
            "root_responsibilities": isinstance(root.get("responsibilities"), list) and bool(root["responsibilities"]),
            "root_ownership_rules": isinstance(root.get("ownership_rules"), list) and bool(root["ownership_rules"]),
            "root_safety": self._valid_safety(root),
        }
        return {
            "module_id": self.MODULE_KEY,
            "backend_manifest": "backend/foundation/global_ecosystem/global_foundation_ecosystem/operating_system/module.json",
            "root_contract": self.ROOT_CONTRACT,
            "checks": checks,
            "contract_valid": all(checks.values()),
            "supported_concerns": ("process", "runtime", "filesystem", "environment", "permissions", "capabilities"),
            "android_implementation": "backend.foundation.global_ecosystem.global_foundation_ecosystem.android",
            "device_management_enabled": False,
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
            "provider_operations_enabled": False,
        }


class IOSFoundationManager:
    """Legacy iOS Swift package contract retained for compatibility."""

    NAME = "IOS FOUNDATION"
    VERSION = "1.0.0"

    def __init__(self):
        self.repository_root = Path(__file__).resolve().parents[5]
        self.project_path = self.repository_root / "backend" / "mobile" / "ios"
        self.package_file = self.project_path / "Package.swift"

    def project_contract(self):
        if not self.package_file.is_file():
            raise FileNotFoundError(f"iOS Swift package manifest not found: {self.package_file}")
        content = self.package_file.read_text(encoding="utf-8")
        if 'name: "SupremeSetuHubIOS"' not in content:
            raise ValueError("iOS Swift package name is missing or incorrect")
        return {
            "project_path": "backend/mobile/ios",
            "manifest_path": "backend/mobile/ios/Package.swift",
            "platform": "iOS",
            "minimum_ios_version": "16.0",
            "build_verified": False,
        }

    def status(self):
        contract = self.project_contract()
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONFIGURED",
            "project_path": contract["project_path"],
            "build_verified": False,
        }
