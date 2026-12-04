"""Read-only metadata manager for the Google Workspace Core package."""
from __future__ import annotations
import json
from pathlib import Path

PACKAGE_DIR = Path(__file__).resolve().parent
MANIFEST_PATH = PACKAGE_DIR / "product_manifest.json"
CATALOG_PATH = PACKAGE_DIR / "catalog_scope.json"

def _read(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))

def get_product() -> dict:
    return _read(MANIFEST_PATH)

def get_catalog_scope() -> dict:
    return _read(CATALOG_PATH)

def status() -> dict:
    manifest = get_product()
    return {"success": True, "provider": manifest["provider"], "product_id": manifest["product_id"], "product_name": manifest["product_name"], "mapping_status": manifest["mapping_status"], "live_connection_verified": manifest["live_connection_verified"], "manager_mode": "READ_ONLY_METADATA"}

if __name__ == "__main__":
    print(json.dumps(status(), indent=2))
