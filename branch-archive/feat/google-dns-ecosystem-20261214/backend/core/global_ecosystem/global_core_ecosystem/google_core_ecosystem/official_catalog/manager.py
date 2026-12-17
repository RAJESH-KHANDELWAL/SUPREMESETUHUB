"""Read-only facade for official Google product/service directory snapshots."""
from __future__ import annotations
from typing import Any
from ..official_directory_catalog import get_catalog as get_google_products_directory
from ..google_cloud_official_catalog import get_catalog as get_google_cloud_products

OFFICIAL_SOURCES = {
    "google_products_directory": "https://about.google/products/",
    "google_cloud_products": "https://cloud.google.com/products",
    "google_cloud_documentation_product_list": "https://docs.cloud.google.com/docs/product-list",
    "google_developer_products": "https://developers.google.com/products",
}

class GoogleOfficialCatalogManager:
    PROVIDER = "GOOGLE"
    LAYER = "CORE"

    def list_catalogs(self) -> dict[str, Any]:
        return {
            "provider": self.PROVIDER,
            "layer": self.LAYER,
            "catalogs": [
                {"catalog_id": "google_products_directory", **get_google_products_directory()},
                {"catalog_id": "google_cloud_documentation_product_list", **get_google_cloud_products()},
            ],
            "official_sources": dict(OFFICIAL_SOURCES),
            "live_fetch_performed": False,
        }

    def list_products(self) -> list[dict[str, Any]]:
        rows = []
        for catalog in self.list_catalogs()["catalogs"]:
            for name in catalog["products"]:
                rows.append({
                    "product_name": name,
                    "source_catalog_id": catalog["catalog_id"],
                    "source_url": catalog["source_url"],
                    "source_updated": catalog.get("source_updated"),
                    "api_status": "NOT_ASSESSED",
                })
        return rows

    def status(self) -> dict[str, Any]:
        catalogs = self.list_catalogs()["catalogs"]
        return {
            "provider": self.PROVIDER,
            "layer": self.LAYER,
            "catalog_count": len(catalogs),
            "product_record_count": len(self.list_products()),
            "official_sources": list(OFFICIAL_SOURCES.values()),
            "live_fetch_performed": False,
            "live_provider_connection_verified": False,
        }
