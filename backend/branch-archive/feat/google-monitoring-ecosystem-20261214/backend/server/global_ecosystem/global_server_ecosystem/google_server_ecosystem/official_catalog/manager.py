"""Read-only service contract for source-attributed Google catalogs."""

from __future__ import annotations

from typing import Any

PRODUCTS_URL = "https://about.google/products/"
CLOUD_PRODUCTS_URL = "https://cloud.google.com/products"
CLOUD_DOCS_URL = "https://docs.cloud.google.com/docs/product-list"
API_DISCOVERY_URL = "https://www.googleapis.com/discovery/v1/apis"
DEVELOPER_PRODUCTS_URL = "https://developers.google.com/products"


class GoogleOfficialCatalogServerManager:
    """Expose catalog records through an explicitly injected provider.

    The manager is deliberately offline by default. It does not fetch Google
    sources, configure credentials, or start an HTTP server.
    """

    PROVIDER = "GOOGLE"
    SERVICE_ID = "google-official-catalog"

    def __init__(self, catalog_provider: Any | None = None) -> None:
        self.catalog_provider = catalog_provider

    def describe(self) -> dict[str, Any]:
        return {
            "provider": self.PROVIDER,
            "service_id": self.SERVICE_ID,
            "service_type": "READ_ONLY_CATALOG_SERVICE",
            "source_catalogs": {
                "products": PRODUCTS_URL,
                "cloud_products": CLOUD_PRODUCTS_URL,
                "cloud_documentation": CLOUD_DOCS_URL,
                "api_discovery": API_DISCOVERY_URL,
                "developer_products": DEVELOPER_PRODUCTS_URL,
            },
            "operations": ["status", "list_products", "list_apis"],
            "authentication_required_for_live_google_api_calls": True,
            "live_google_connection_verified": False,
            "http_server_started": False,
        }

    def status(self) -> dict[str, Any]:
        return {
            "provider": self.PROVIDER,
            "service_id": self.SERVICE_ID,
            "status": "CATALOG_CONTRACT_READY",
            "provider_configured": self.catalog_provider is not None,
            "network_fetch_performed": False,
            "live_google_connection_verified": False,
        }

    def list_products(self) -> list[dict[str, Any]]:
        method = getattr(self.catalog_provider, "list_products", None)
        if not callable(method):
            return []
        return method()

    def list_apis(
        self, discovery_document: dict[str, Any] | None = None
    ) -> list[dict[str, Any]]:
        method = getattr(self.catalog_provider, "list_apis", None)
        if not callable(method) or discovery_document is None:
            return []
        return method(discovery_document)
