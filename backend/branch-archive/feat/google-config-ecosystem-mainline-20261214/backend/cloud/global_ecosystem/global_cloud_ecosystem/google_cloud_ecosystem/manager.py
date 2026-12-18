"""Read-only manager for the Google Cloud catalogue; no resources are provisioned."""
from __future__ import annotations
from pathlib import Path
from typing import Any
from .catalog import load_catalog, list_categories, list_products as list_catalog_products
from .product_catalog import load_index

class GoogleCloudEcosystemManager:
    NAME = "GOOGLE CLOUD ECOSYSTEM"
    PROVIDER = "Google Cloud"
    LAYER = "CLOUD"

    def status(self) -> dict[str, Any]:
        catalog = load_catalog()
        index = load_index()
        return {
            "provider": self.PROVIDER, "layer": self.LAYER, "ecosystem": self.NAME,
            "status": "OFFICIAL_CATALOGUE_SNAPSHOT_READY",
            "product_count": index["product_count"], "category_count": index["category_count"],
            "source_url": index["source_url"], "source_page_last_updated": index["source_page_last_updated"],
            "retrieval_date": index["retrieval_date"], "live_connection_verified": False,
            "credentials_configured": False, "resources_provisioned": False, "provisioning_enabled": False,
            "normalized_index_count": len(index["product_ecosystems"]),
            "legacy_catalog_count": catalog["product_count"],
        }

    def list_categories(self) -> list[dict[str, Any]]:
        return list_categories()

    def list_products(self, category: str | None = None) -> list[dict[str, Any]]:
        return list_catalog_products(category)

    def get_product(self, product_id: str) -> dict[str, Any] | None:
        return next((item for item in list_catalog_products() if item["id"] == product_id), None)

    def diagnostics(self) -> dict[str, Any]:
        catalog = load_catalog()
        root = Path(__file__).resolve().parent
        missing_categories = [c["id"] for c in catalog["categories"] if not (root / "categories" / c["id"]).is_dir()]
        missing_product_records = [
            p["slug"] for category in catalog["categories"] for p in category["products"]
            if not (root / "categories" / p["category"] / p["slug"] / "catalog_scope.json").is_file()
        ]
        return {
            "status": "ok" if not missing_categories and not missing_product_records else "incomplete",
            "category_directories_missing": missing_categories,
            "product_records_missing": missing_product_records,
            "live_connectivity": "not_verified",
        }

def get_manager() -> GoogleCloudEcosystemManager:
    return GoogleCloudEcosystemManager()

__all__ = ["GoogleCloudEcosystemManager", "get_manager"]
