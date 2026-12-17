"""Validate CORE/API catalog records and prepare deterministic ingestion batches."""
from __future__ import annotations
from typing import Any, Iterable

class GoogleOfficialCatalogEngine:
    PROVIDER = "GOOGLE"
    LAYER = "ENGINE"
    SCHEMA_VERSION = "2.0.0"

    @staticmethod
    def _identity(row: dict[str, Any], key: str) -> str | None:
        value = row.get(key)
        if not isinstance(value, str) or not value.strip():
            return None
        return value.strip()

    def _records(self, records: Iterable[dict[str, Any]], key: str, label: str):
        accepted, errors, seen = [], [], set()
        for index, record in enumerate(records):
            if not isinstance(record, dict):
                errors.append(f"{label}_INVALID:{index}")
                continue
            identity = self._identity(record, key)
            if identity is None and key == "product_id":
                name = self._identity(record, "product_name")
                identity = f"google:{'-'.join(name.casefold().split())}" if name else None
            if identity is None:
                errors.append(f"{label}_IDENTITY_MISSING:{index}")
                continue
            if identity in seen:
                errors.append(f"{label}_DUPLICATE:{identity}")
                continue
            if record.get("provider", "GOOGLE") != "GOOGLE":
                errors.append(f"{label}_PROVIDER_MISMATCH:{identity}")
                continue
            urls = record.get("source_urls") or ([record.get("source_url")] if record.get("source_url") else [])
            urls = [url for url in urls if isinstance(url, str) and url.startswith("https://")]
            if not urls:
                errors.append(f"{label}_SOURCE_MISSING:{identity}")
                continue
            normalized = dict(record)
            normalized.setdefault(key, identity)
            normalized["provider"] = "GOOGLE"
            normalized["source_urls"] = sorted(set(urls))
            normalized.setdefault("source_url", normalized["source_urls"][0])
            seen.add(identity)
            accepted.append(normalized)
        return accepted, errors

    def prepare_batch(self, products: Iterable[dict[str, Any]], apis: Iterable[dict[str, Any]],
                      relationships: Iterable[dict[str, Any]] = ()) -> dict[str, Any]:
        product_rows, product_errors = self._records(products, "product_id", "PRODUCT")
        api_rows, api_errors = self._records(apis, "api_id", "API")
        product_ids = {row["product_id"] for row in product_rows}
        api_ids = {row["api_id"] for row in api_rows}
        relation_rows, relation_errors = [], []
        for index, relation in enumerate(relationships):
            if not isinstance(relation, dict) or relation.get("product_id") not in product_ids or relation.get("api_id") not in api_ids:
                relation_errors.append(f"RELATIONSHIP_ENDPOINT_INVALID:{index}")
                continue
            evidence = relation.get("evidence_url")
            if not isinstance(evidence, str) or not evidence.startswith("https://"):
                relation_errors.append(f"RELATIONSHIP_EVIDENCE_REQUIRED:{index}")
                continue
            relation_rows.append({
                "product_id": relation["product_id"], "api_id": relation["api_id"],
                "relationship": relation.get("relationship", "EXPOSES_OR_SUPPORTS"),
                "evidence_url": evidence, "verification": "SOURCE_EVIDENCED",
            })
        errors = product_errors + api_errors + relation_errors
        sources = sorted({url for row in product_rows + api_rows for url in row["source_urls"]})
        return {
            "schema_version": self.SCHEMA_VERSION, "provider": self.PROVIDER, "layer": self.LAYER,
            "products": product_rows, "apis": api_rows, "relationships": relation_rows,
            "sources": [{"url": url} for url in sources],
            "counts": {"products": len(product_rows), "apis": len(api_rows), "relationships": len(relation_rows)},
            "validation_errors": errors, "ready_for_storage": not errors,
            "execution_performed": False, "provider_fetch_performed": False,
            "product_api_relationships_inferred": False, "relationship_inference_enabled": False,
        }
