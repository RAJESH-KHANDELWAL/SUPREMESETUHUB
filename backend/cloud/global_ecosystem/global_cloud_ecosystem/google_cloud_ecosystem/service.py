"""Google Cloud provider descriptor; intentionally does not create live clients."""
from __future__ import annotations
from typing import Any
from .catalog import load_catalog

class GoogleCloudEcosystem:
    provider_id = "google_cloud"
    display_name = "Google Cloud"

    def describe(self) -> dict[str, Any]:
        catalog = load_catalog()
        return {
            "provider_id": self.provider_id,
            "display_name": self.display_name,
            "capabilities": [item["id"] for item in catalog["categories"]],
            "catalog_product_count": catalog["product_count"],
            "catalog_source_url": catalog["source"]["url"],
            "connection_status": "not_configured",
            "live_connection_verified": False,
        }
