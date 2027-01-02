"""Root manager for Google's provider-level ecosystem catalog."""
from __future__ import annotations
from typing import Any
import json
from pathlib import Path

from .official_inventory import get_official_inventory


class GoogleEcosystemManager:
    NAME = "GOOGLE ECOSYSTEM"
    PROVIDER = "Google"
    ROOT_PATH = "backend/global_ecosystem/google_ecosystem"

    def classification(self) -> dict[str, Any]:
        return json.loads(Path(__file__).with_name("namespace_classification.json").read_text(encoding="utf-8"))

    def governance(self) -> dict[str, Any]:
        root = Path(__file__).parent
        return {name: json.loads((root / name / "official_sources.json").read_text(encoding="utf-8")) for name in self.classification()["governance"]}

    def status(self) -> dict[str, Any]:
        inventory = get_official_inventory()
        return {
            "success": True,
            "provider": self.PROVIDER,
            "ecosystem": self.NAME,
            "root_path": self.ROOT_PATH,
            "existing_product_namespace_count": len(self.classification()["products"]),
            "technical_layer_count": len(self.classification()["technical_layers"]),
            "governance_ecosystem_count": len(self.classification()["governance"]),
            "governance": self.governance(),
            "official_source_count": len(inventory["sources"]),
            "official_global_total": inventory["single_official_global_total"],
            "catalogs": inventory["sources"],
            "official_source_sync_available": True,
            "official_source_sync_module": "official_source_sync.py",
            "live_google_api_discovery_fetched": False,
            "live_google_product_catalog_fetched": False,
        }

    def official_inventory(self) -> dict[str, Any]:
        return get_official_inventory()

    def sync_official_sources(self) -> dict[str, Any]:
        """Explicitly fetch Google's official public catalogs and save snapshots."""
        from .official_source_sync import sync_all
        return sync_all()

    def product_scope(self, slug: str) -> dict[str, Any]:
        """Read a registered product reference without contacting Google."""
        if slug not in self.list_product_namespaces():
            raise ValueError("Unknown Google product namespace")
        path = Path(__file__).parent / slug / "catalog_scope.json"
        scope = json.loads(path.read_text(encoding="utf-8"))
        if scope.get("slug") != slug:
            raise ValueError("Product scope mismatch")
        return scope

    def check_access(self, slug: str, token_provider, *, resource: str | None = None,
                     transport=None) -> dict[str, Any]:
        """Explicit read-only check with a token supplied by the host application."""
        from backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem.client import GoogleAPIClient

        self.product_scope(slug)
        client = GoogleAPIClient(token_provider, transport=transport)
        return client.check_access(slug, resource)

    def layer_coverage(self) -> dict[str, list[str]]:
        """List documented mappings independently of live connectivity."""
        groups = self.classification()
        result = {name[7:-10].upper(): [] for name in groups["technical_layers"]}
        for slug in groups["products"]:
            for layer in self.product_scope(slug)["layer_evidence"]:
                result[layer].append(slug)
        return result

    def list_product_namespaces(self) -> list[str]:
        return list(self.classification()["products"])


def get_manager() -> GoogleEcosystemManager:
    return GoogleEcosystemManager()


__all__ = ["GoogleEcosystemManager", "get_manager"]
