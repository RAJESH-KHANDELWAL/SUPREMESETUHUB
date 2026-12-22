"""Metadata-only facade for Adobe's official API discovery sources."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any


class AdobeProviderAPIManager:
    PROVIDER = "Adobe"
    LAYER = "API"
    DATA_POLICY = "ADOBE_OFFICIAL_PUBLIC_DATA_ONLY"
    REGISTRY = Path(__file__).with_name("official_sources.json")

    def status(self) -> dict[str, Any]:
        registry = self._load_registry()
        return {
            "provider": self.PROVIDER,
            "layer": self.LAYER,
            "source": "Adobe Developer API Catalog",
            "catalog_scope": registry["catalog_scope"],
            "data_policy": self.DATA_POLICY,
            "official_source_count": len(registry["sources"]),
            "network_request_performed": False,
            "product_endpoint_catalogs_populated": 0,
            "live_api_connection_verified": False,
        }

    def list_official_sources(self) -> list[dict[str, Any]]:
        return list(self._load_registry()["sources"])

    @classmethod
    def _load_registry(cls) -> dict[str, Any]:
        data = json.loads(cls.REGISTRY.read_text(encoding="utf-8"))
        if data.get("provider") != cls.PROVIDER:
            raise ValueError("ADOBE_PROVIDER_REGISTRY_MISMATCH")
        if data.get("classification") != "adobe_owned_public_api_catalog_metadata_only":
            raise ValueError("ADOBE_PROVIDER_REGISTRY_CLASSIFICATION_INVALID")
        return data


__all__ = ["AdobeProviderAPIManager"]
