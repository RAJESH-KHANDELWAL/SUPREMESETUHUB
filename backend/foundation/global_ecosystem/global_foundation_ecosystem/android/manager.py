"""Backend Android adapter and Root contract validator."""
from pathlib import Path
import json
import re


class AndroidFoundationManager:
    NAME = "ANDROID FOUNDATION"
    VERSION = "1.1.0"
    MODULE_KEY = "android"

    def __init__(self):
        self.repository_root = Path(__file__).resolve().parents[5]
        self.module_path = Path(__file__).resolve().parent
        self.backend_manifest_path = self.module_path / "module.json"
        self.root_manifest_path = (
            self.repository_root / "foundation" / "global_ecosystem"
            / "global_foundation_ecosystem" / self.MODULE_KEY / "module.json"
        )
        self.project_path = (
            self.repository_root / "backend" / "android" / "global_ecosystem"
            / "global_android_ecosystem" / "native_android_app"
        )
        self.app_module_path = self.project_path / "app"
        self.build_file = self.app_module_path / "build.gradle"

    @staticmethod
    def _load_json(path, label):
        if not path.is_file():
            raise FileNotFoundError(f"{label} not found: {path}")
        try:
            return json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            raise ValueError(f"{label} is not valid JSON: {path}") from exc

    @staticmethod
    def _match(pattern, content, label):
        match = re.search(pattern, content, re.MULTILINE)
        if not match:
            raise ValueError(f"Android Gradle configuration is missing {label}")
        return match.group(1)

    def validate_contract(self):
        backend = self._load_json(self.backend_manifest_path, "Backend Android manifest")
        root = self._load_json(self.root_manifest_path, "Root Android contract")
        expected_root_contract = (
            "foundation/global_ecosystem/global_foundation_ecosystem/android/module.json"
        )
        if backend.get("module_id") != self.MODULE_KEY:
            raise ValueError("Backend Android module_id mismatch")
        if backend.get("layer") != "backend_foundation" or backend.get("scope") != "backend":
            raise ValueError("Backend Android layer/scope mismatch")
        if backend.get("root_contract") != expected_root_contract:
            raise ValueError("Backend Android root_contract path mismatch")
        if root.get("module_id") != self.MODULE_KEY:
            raise ValueError("Root Android contract module_id mismatch")
        if root.get("layer") != "global_foundation" or root.get("scope") != "global":
            raise ValueError("Root Android contract layer/scope mismatch")
        for key in ("responsibilities", "ownership_rules"):
            if not isinstance(backend.get(key), list) or not backend[key]:
                raise ValueError(f"Backend Android manifest requires non-empty {key}")
            if not isinstance(root.get(key), list) or not root[key]:
                raise ValueError(f"Root Android contract requires non-empty {key}")
        safety = backend.get("safety")
        if not isinstance(safety, dict) or not safety:
            raise ValueError("Backend Android manifest requires safety rules")
        return {
            "module_id": self.MODULE_KEY,
            "backend_contract_valid": True,
            "root_contract_valid": True,
            "responsibilities_valid": True,
            "ownership_rules_valid": True,
            "safety_rules_valid": True,
            "implementation_status": backend.get("implementation_status", "unspecified"),
        }

    def project_contract(self):
        if not self.build_file.is_file():
            raise FileNotFoundError(f"Android app build file not found: {self.build_file}")
        content = self.build_file.read_text(encoding="utf-8")
        return {
            "project_path": "backend/android/global_ecosystem/global_android_ecosystem/native_android_app",
            "app_module_path": "backend/android/global_ecosystem/global_android_ecosystem/native_android_app/app",
            "application_id": self._match(r"applicationId[ \t]+['\"]([^'\"]+)['\"]", content, "applicationId"),
            "namespace": self._match(r"namespace[ \t]+['\"]([^'\"]+)['\"]", content, "namespace"),
            "compile_sdk": int(self._match(r"compileSdk[ \t]+([0-9]+)", content, "compileSdk")),
            "min_sdk": int(self._match(r"minSdk[ \t]+([0-9]+)", content, "minSdk")),
            "target_sdk": int(self._match(r"targetSdk[ \t]+([0-9]+)", content, "targetSdk")),
            "java_version": int(self._match(r"sourceCompatibility[ \t]+JavaVersion[.]VERSION_([0-9]+)", content, "Java source compatibility")),
            "release_task": ":app:bundleRelease",
            "release_artifact": "backend/android/global_ecosystem/global_android_ecosystem/native_android_app/app/build/outputs/bundle/release/app-release.aab",
            "build_verified": False,
        }

    def status(self):
        contract = self.validate_contract()
        project = self.project_contract()
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "CONTRACT_VALIDATED",
            "contract": contract,
            "project": project,
            "build_verified": False,
            "implementation_operations_enabled": False,
        }


def get_manager():
    return AndroidFoundationManager()
