"""Canonical, source-attributed facade for official Google product catalog snapshots."""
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

def _slug(value: str) -> str:
    return "-".join(value.casefold().split())

class GoogleOfficialCatalogManager:
    PROVIDER = "GOOGLE"
    LAYER = "CORE"
    SCHEMA_VERSION = "2.0.0"

    def list_catalogs(self) -> dict[str, Any]:
        return {
            "provider": self.PROVIDER, "layer": self.LAYER,
            "schema_version": self.SCHEMA_VERSION,
            "catalogs": [
                {"catalog_id": "google_products_directory", **get_google_products_directory()},
                {"catalog_id": "google_cloud_documentation_product_list", **get_google_cloud_products()},
            ],
            "official_sources": dict(OFFICIAL_SOURCES),
            "is_exhaustive_master_catalog": False,
            "live_fetch_performed": False,
        }

    def list_products(self) -> list[dict[str, Any]]:
        records: dict[str, dict[str, Any]] = {}
        for catalog in self.list_catalogs()["catalogs"]:
            for name in catalog["products"]:
                key = " ".join(name.casefold().split())
                row = records.setdefault(key, {
                    "product_id": f"google:{_slug(name)}",
                    "provider": self.PROVIDER,
                    "product_name": name,
                    "display_name": name,
                    "source_catalog_id": catalog["catalog_id"],
                    "source_catalogs": [],
                    "source_url": catalog["source_url"],
                    "source_urls": [],
                    "source_updated": catalog.get("source_updated"),
                    "api_status": "NOT_ASSESSED",
                    "regional_availability": "NOT_ASSESSED",
                    "lifecycle_status": "NOT_ASSESSED",
                })
                if catalog["catalog_id"] not in row["source_catalogs"]:
                    row["source_catalogs"].append(catalog["catalog_id"])
                if catalog["source_url"] not in row["source_urls"]:
                    row["source_urls"].append(catalog["source_url"])
        return sorted(records.values(), key=lambda row: row["product_name"].casefold())

    def get_product(self, product_id_or_name: str) -> dict[str, Any] | None:
        query = product_id_or_name.strip().casefold()
        return next((row for row in self.list_products()
                     if row["product_id"].casefold() == query or row["product_name"].casefold() == query), None) if query else None

    def status(self) -> dict[str, Any]:
        catalogs = self.list_catalogs()["catalogs"]
        return {
            "provider": self.PROVIDER, "layer": self.LAYER,
            "catalog_count": len(catalogs), "product_record_count": len(self.list_products()),
            "official_sources": list(OFFICIAL_SOURCES.values()),
            "coverage": "MULTI_SOURCE_PARTIAL_NOT_SINGLE_MASTER",
            "live_fetch_performed": False, "live_provider_connection_verified": False,
        }
