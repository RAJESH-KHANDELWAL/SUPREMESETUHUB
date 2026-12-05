"""Metadata-only Google Workspace Admin Core service."""
import json
from pathlib import Path


class ProductCoreService:
    def describe(self):
        manifest_path = Path(__file__).with_name("ecosystem_manifest.json")
        return json.loads(manifest_path.read_text(encoding="utf-8"))

    def readiness(self):
        manifest = self.describe()
        return {
            "product_id": manifest["product_id"],
            "catalog_ready": True,
            "live_connection": False,
            "status": "ADAPTER_NOT_VERIFIED",
        }
