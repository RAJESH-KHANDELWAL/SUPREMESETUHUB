"""Read-only metadata manager for the Google Workspace Core package."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

PACKAGE_DIR = Path(__file__).resolve().parent
MANIFEST_PATH = PACKAGE_DIR / "product_manifest.json"
CATALOG_PATH = PACKAGE_DIR / "catalog_scope.json"
METADATA_FILES = {
    "official_inventory": "official_inventory.json",
    "capability_matrix": "capability_matrix.json",
    "api_registry": "api_registry.json",
    "security_and_authorization": "security_and_authorization.json",
    "product_relationships": "product_relationships.json",
}

def _read(path: Path) -> dict[str, Any]:
    return json.loads(path.read_text(encoding="utf-8"))

def get_product() -> dict[str, Any]:
    return _read(MANIFEST_PATH)

def get_catalog_scope() -> dict[str, Any]:
    return _read(CATALOG_PATH)

def get_metadata(name: str) -> dict[str, Any]:
    if name not in METADATA_FILES:
        raise KeyError(f"Unknown Workspace metadata document: {name}")
    return _read(PACKAGE_DIR / METADATA_FILES[name])

def get_full_catalog() -> dict[str, Any]:
    return {name: get_metadata(name) for name in METADATA_FILES}

def status() -> dict[str, Any]:
    manifest = get_product()
    inventory = get_metadata("official_inventory")
    apis = get_metadata("api_registry")
    capabilities = get_metadata("capability_matrix")
    return {
        "success": True,
        "provider": manifest["provider"],
        "product_id": manifest["product_id"],
        "product_name": manifest["product_name"],
        "mapping_status": manifest["mapping_status"],
        "suite_component_count": len(inventory["suite_components"]),
        "documented_api_surface_count": len(apis["api_surfaces"]),
        "mcp_server_count": len(apis["mcp_servers"]),
        "capability_domain_count": len(capabilities["domains"]),
        "metadata_documents": list(METADATA_FILES),
        "live_connection_verified": False,
        "manager_mode": "READ_ONLY_METADATA",
    }

if __name__ == "__main__":
    print(json.dumps(status(), indent=2))
