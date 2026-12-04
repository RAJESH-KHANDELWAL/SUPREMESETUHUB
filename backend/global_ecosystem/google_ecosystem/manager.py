"""Provider-level Google manager for the six-layer architecture.

This manager reports local catalogue and repository structure only. It does
not authenticate to Google, call Google APIs, provision cloud resources, or
claim live provider connectivity.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from backend.global_ecosystem.google_ecosystem.runtime.service import GoogleEcosystemService

ROOT = Path(__file__).resolve().parent
MANIFEST_PATH = ROOT / "provider_manifest.json"


class GoogleProviderManager:
    NAME = "GOOGLE ECOSYSTEM"
    PROVIDER_ID = "google"

    def __init__(self) -> None:
        self._service = GoogleEcosystemService()
        self._manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))

    def manifest(self) -> dict[str, Any]:
        return json.loads(json.dumps(self._manifest))

    def list_offerings(self) -> list[dict[str, Any]]:
        return self._service.catalog()

    def get_offering(self, offering_id: str) -> dict[str, Any] | None:
        return self._service.get_product(offering_id)

    def layer_status(self) -> list[dict[str, Any]]:
        repository_root = ROOT.parents[2]
        result = []
        for layer in self._manifest["layers"]:
            path = repository_root / layer["path"]
            result.append({
                "id": layer["id"],
                "name": layer["name"],
                "path": layer["path"],
                "exists": path.is_dir(),
                "manager_python_exists": (path / "manager.py").is_file(),
                "manager_php_exists": (path / "manager.php").is_file(),
                "test_entry_exists": (path / "test.py").is_file() or (path / "tests").is_dir(),
            })
        return result

    def status(self) -> dict[str, Any]:
        offerings = self.list_offerings()
        layers = self.layer_status()
        return {
            "provider": self.PROVIDER_ID,
            "ecosystem": self.NAME,
            "status": "ARCHITECTURE_REGISTERED",
            "local_offering_count": len(offerings),
            "local_offering_snapshot_is_exhaustive": False,
            "layer_count": len(layers),
            "layers": layers,
            "all_layer_roots_exist": all(item["exists"] for item in layers),
            "all_layer_managers_present": all(item["manager_python_exists"] for item in layers),
            "live_google_connection_verified": False,
            "remote_requests_performed": 0,
        }


def get_manager() -> GoogleProviderManager:
    return GoogleProviderManager()


__all__ = ["GoogleProviderManager", "get_manager"]
