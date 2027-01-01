"""Database-facing contract for source-attributed Google catalog records.

No database connection or network request is made by this module.
"""
from __future__ import annotations

from typing import Any, Iterable
from urllib.parse import urlparse

GOOGLE_OFFICIAL_SOURCES = {
    "products": "https://about.google/products/",
    "cloud_products": "https://cloud.google.com/products",
    "cloud_documentation": "https://docs.cloud.google.com/docs/product-list",
    "api_discovery": "https://www.googleapis.com/discovery/v1/apis",
    "discovery_directory": "https://discovery.googleapis.com/discovery/v1/apis",
    "developer_products": "https://developers.google.com/products",
}


class GoogleOfficialCatalogDatabaseManager:
    PROVIDER = "GOOGLE"
    NAMESPACE = "google_official_catalog"

    def __init__(self, repository: Any | None = None) -> None:
        self.repository = repository

    @staticmethod
    def normalize_records(
        records: Iterable[dict[str, Any]], *, record_type: str
    ) -> list[dict[str, Any]]:
        if record_type not in {"product", "api"}:
            raise ValueError("RECORD_TYPE_MUST_BE_PRODUCT_OR_API")
        identity_key = "product_name" if record_type == "product" else "api_id"
        normalized: list[dict[str, Any]] = []
        seen: set[str] = set()
        allowed_hosts = {urlparse(url).hostname for url in GOOGLE_OFFICIAL_SOURCES.values()}
        for row in records:
            if not isinstance(row, dict):
                continue
            identity = row.get(identity_key)
            source = row.get("source_url")
            if not isinstance(identity, str) or not identity.strip():
                continue
            if not isinstance(source, str):
                continue
            try:
                parsed = urlparse(source.strip())
                if (parsed.scheme != "https" or parsed.hostname not in allowed_hosts
                        or parsed.username is not None or parsed.port not in (None, 443)):
                    continue
            except ValueError:
                continue
            key = identity.strip()
            if key in seen:
                continue
            seen.add(key)
            normalized.append({
                **row,
                identity_key: key,
                "provider": "GOOGLE",
                "record_type": record_type,
                "source_url": source.strip(),
                "verification_status": row.get(
                    "verification_status", "SOURCE_ATTRIBUTED_NOT_LIVE_VERIFIED"
                ),
            })
        return normalized

    def prepare_snapshot(
        self,
        snapshot_id: str,
        products: Iterable[dict[str, Any]],
        apis: Iterable[dict[str, Any]],
    ) -> dict[str, Any]:
        if not isinstance(snapshot_id, str) or not snapshot_id.strip():
            raise ValueError("SNAPSHOT_ID_REQUIRED")
        product_rows = self.normalize_records(products, record_type="product")
        api_rows = self.normalize_records(apis, record_type="api")
        return {
            "snapshot_id": snapshot_id.strip(),
            "provider": self.PROVIDER,
            "namespace": self.NAMESPACE,
            "products": product_rows,
            "apis": api_rows,
            "sources": dict(GOOGLE_OFFICIAL_SOURCES),
            "counts": {"products": len(product_rows), "apis": len(api_rows)},
            "database_write_performed": False,
            "live_google_connection_verified": False,
        }

    def save_snapshot(self, snapshot: dict[str, Any]) -> Any:
        if self.repository is None:
            raise RuntimeError("DATABASE_REPOSITORY_NOT_CONFIGURED")
        save = getattr(self.repository, "save_snapshot", None)
        if not callable(save):
            raise TypeError("REPOSITORY_MUST_IMPLEMENT_SAVE_SNAPSHOT")
        if (
            not isinstance(snapshot, dict)
            or snapshot.get("provider") != self.PROVIDER
            or snapshot.get("namespace") != self.NAMESPACE
        ):
            raise ValueError("INVALID_GOOGLE_CATALOG_SNAPSHOT")
        if not all(isinstance(snapshot.get(key), list) for key in ("products", "apis")):
            raise ValueError("INVALID_GOOGLE_CATALOG_SNAPSHOT")
        validated = self.prepare_snapshot(
            snapshot.get("snapshot_id"), snapshot["products"], snapshot["apis"]
        )
        if validated != snapshot:
            raise ValueError("INVALID_GOOGLE_CATALOG_SNAPSHOT")
        return save(validated)

    def status(self) -> dict[str, Any]:
        return {
            "provider": self.PROVIDER,
            "layer": "DATABASE",
            "namespace": self.NAMESPACE,
            "sources": dict(GOOGLE_OFFICIAL_SOURCES),
            "repository_configured": self.repository is not None,
            "database_connection_verified": False,
            "live_catalog_sync_enabled": False,
        }
