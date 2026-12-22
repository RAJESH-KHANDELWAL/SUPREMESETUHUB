"""Google Provider API facade over the canonical official Discovery parser."""
from __future__ import annotations

from typing import Any

from ..official_catalog.manager import (
    DISCOVERY_DIRECTORY_URL,
    DISCOVERY_DOCUMENTATION_URL,
    GoogleOfficialAPICatalogManager,
    normalize_discovery_directory,
)


class GoogleProviderAPIManager:
    PROVIDER = "Google"
    LAYER = "API"
    SOURCE = "Google API Discovery Service"

    def __init__(self) -> None:
        self._catalog = GoogleOfficialAPICatalogManager()

    def status(self) -> dict[str, Any]:
        return {
            "provider": self.PROVIDER,
            "layer": self.LAYER,
            "source": self.SOURCE,
            "directory_url": DISCOVERY_DIRECTORY_URL,
            "documentation_url": DISCOVERY_DOCUMENTATION_URL,
            "data_policy": "GOOGLE_OFFICIAL_PUBLIC_DATA_ONLY",
            "network_request_performed": False,
            "live_product_api_connection_verified": False,
        }

    def list_apis(self, official_directory_payload: dict[str, Any]) -> list[dict[str, Any]]:
        return normalize_discovery_directory(official_directory_payload)

    def fetch_apis(self, *, timeout_seconds: float = 15) -> list[dict[str, Any]]:
        """Fetch Google's public directory only when explicitly requested."""
        return self._catalog.fetch_apis(timeout_seconds=timeout_seconds)


__all__ = ["GoogleProviderAPIManager"]
