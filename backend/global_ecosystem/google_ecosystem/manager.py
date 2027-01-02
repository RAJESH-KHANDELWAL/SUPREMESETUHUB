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

    def audit_all(self, *, providers=None, resources=None, transport=None):
        """Audit every package. Only explicitly selected slugs can contact Google."""
        from collections import Counter, defaultdict
        from backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem.client import (
            ACCESS_CHECKS, RESOURCE_CHECKS,
        )

        providers = providers or {}
        resources = resources or {}
        if set(providers) - ACCESS_CHECKS or set(resources) - RESOURCE_CHECKS:
            raise ValueError("UNSUPPORTED_CHECK")
        source = Path(__file__).parent / "google_official_data" / "google_api_discovery_directory.json"
        directory = json.loads(source.read_text(encoding="utf-8"))
        versions = defaultdict(list)
        for item in directory["items"]:
            versions[item["name"]].append(item["id"])
        rows = []
        for slug in self.list_product_namespaces():
            row = {"slug": slug, "verified": False}
            rows.append(row)
            try:
                scope = self.product_scope(slug)
                names = scope.get("discovery_api_names", [])
                row["api_ids"] = sorted(key for name in names for key in versions.get(name, []))
                row["layers"] = sorted(scope["layer_evidence"])
                row["scope"] = scope["reference"]["scope"]
                if set(names) - versions.keys():
                    row["status"] = "directory_mismatch"
                elif row["scope"] == "historical_or_legacy":
                    row["status"] = "historical_or_legacy"
                elif slug not in ACCESS_CHECKS:
                    row["status"] = "no_metadata_check"
                else:
                    missing = []
                    if not callable(providers.get(slug)):
                        missing.append("token_provider")
                    if slug in RESOURCE_CHECKS and not resources.get(slug):
                        missing.append("resource")
                    if missing:
                        row.update(status="not_configured", missing=missing)
                        continue
                    try:
                        row.update(self.check_access(slug, providers[slug],
                                                     resource=resources.get(slug), transport=transport))
                    except Exception:
                        # Provider errors can contain credentials. Do not serialize them.
                        row["status"] = "input_or_provider_error"
                        continue
                    code = row["status_code"]
                    row["status"] = "verified" if row["verified"] else {
                        0: "transport_error", 401: "authentication_failed", 403: "access_denied",
                        404: "not_found", 429: "rate_limited",
                    }.get(code, "invalid_response" if 200 <= code < 300 else "http_error")
            except (OSError, KeyError, TypeError, ValueError):
                row["status"] = "invalid_scope"
        return {
            "directory_date": directory["retrieved_date"],
            "api_versions": len(directory["items"]), "api_names": len(versions),
            "product_count": len(rows),
            "mapped_products": sum(bool(row.get("api_ids")) for row in rows),
            "counts": dict(Counter(row["status"] for row in rows)),
            "products": rows,
        }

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


if __name__ == "__main__":
    print(json.dumps(get_manager().audit_all(), indent=2))
