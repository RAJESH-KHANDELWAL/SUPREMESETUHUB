"""Backend Global Foundation Ecosystem manager."""
from pathlib import Path
import json

FOUNDATION_DOMAINS = (
    "android", "audit", "backup", "core", "database", "dependencies",
    "file_manager", "history", "identity", "operating_system",
    "rebackup", "recovery", "redatabase", "registry", "rehistory",
    "rerecovery", "resecurity", "restorage", "resync", "security",
    "storage", "sync",
)


class GlobalFoundationEcosystemManager:
    NAME = "BACKEND GLOBAL FOUNDATION ECOSYSTEM"
    VERSION = "1.7.0"
    IMPLEMENTATION_STATUS = "MIXED_INTEGRATION_AND_SCAFFOLD"

    def __init__(self):
        self.root = Path(__file__).resolve().parent
        self.repository_root = self.root.parents[3]
        self.status = "READY"

    def initialize(self):
        return self.health()

    def health(self):
        checks = {
            name: (self.root / name).is_file()
            for name in ("__init__.py", "manager.py", "manager.php")
        }
        domain_details = {}
        for name in FOUNDATION_DOMAINS:
            domain_root = self.root / name
            manifest_path = domain_root / "module.json"
            try:
                manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            except (OSError, json.JSONDecodeError):
                manifest = {}

            root_contract = manifest.get("root_contract", "")
            root_contract_path = self.repository_root / root_contract if isinstance(root_contract, str) and root_contract else None
            root_contract_exists = root_contract_path is not None and root_contract_path.is_file()
            try:
                root_manifest = json.loads(root_contract_path.read_text(encoding="utf-8")) if root_contract_exists else {}
            except (OSError, json.JSONDecodeError):
                root_manifest = {}
            root_contract_valid = (
                root_manifest.get("module_id") == name
                and root_manifest.get("layer") == "global_foundation"
                and root_manifest.get("scope") == "global"
            )
            safety = manifest.get("safety", {})
            safety_valid = (
                isinstance(safety, dict)
                and safety.get("secrets_in_repository") is False
                and safety.get("privileged_operations_require_authorization") is True
                and safety.get("destructive_operations_require_explicit_approval") is True
            )
            manifest_valid = (
                manifest.get("module_id") == name
                and manifest.get("layer") == "backend_foundation"
                and manifest.get("scope") == "backend"
                and root_contract_exists
                and root_contract_valid
                and safety_valid
                and isinstance(manifest.get("responsibilities"), list)
                and bool(manifest.get("responsibilities"))
                and isinstance(manifest.get("ownership_rules"), list)
                and bool(manifest.get("ownership_rules"))
                and isinstance(manifest.get("safety"), dict)
            )

            package = domain_root / "global_ecosystem" / f"global_{name}_ecosystem"
            files = {
                item: (package / item).is_file()
                for item in ("README.md", "__init__.py", "manager.py", "manager.php")
            }
            domain_details[name] = {
                "module_manifest": manifest_path.is_file(),
                "module_manifest_valid": manifest_valid,
                "root_contract_exists": root_contract_exists,
                "root_contract_valid": root_contract_valid,
                "safety_valid": safety_valid,
                **files,
            }
            checks[f"domain_{name}"] = package.is_dir()
            checks[f"domain_{name}_module_manifest"] = manifest_path.is_file()
            checks[f"domain_{name}_module_manifest_valid"] = manifest_valid
            checks[f"domain_{name}_root_contract_valid"] = root_contract_valid
            checks[f"domain_{name}_safety_valid"] = safety_valid
            checks[f"domain_{name}_package_init"] = files["__init__.py"]
            checks[f"domain_{name}_python_manager"] = files["manager.py"]
            checks[f"domain_{name}_php_manager"] = files["manager.php"]

        healthy = all(checks.values())
        self.status = "READY" if healthy else "INCOMPLETE"
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": self.status,
            "expected_domain_count": len(FOUNDATION_DOMAINS),
            "present_domain_count": sum(
                checks[f"domain_{name}"] for name in FOUNDATION_DOMAINS
            ),
            "implementation_status": self.IMPLEMENTATION_STATUS,
            "provider_operations_enabled": False,
            "domain_files": domain_details,
            "checks": checks,
            "healthy": healthy,
        }

    def shutdown(self):
        self.status = "STOPPED"
        return {"name": self.NAME, "status": self.status}


def get_manager():
    return GlobalFoundationEcosystemManager()
