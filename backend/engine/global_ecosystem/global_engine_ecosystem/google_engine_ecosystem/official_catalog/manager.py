"""Deterministic ingestion preparation for official Google catalog records."""
from __future__ import annotations
from typing import Any, Iterable

class GoogleOfficialCatalogEngine:
    PROVIDER = "GOOGLE"
    LAYER = "ENGINE"

    @staticmethod
    def _unique_records(records: Iterable[dict[str, Any]], key: str) -> tuple[list[dict[str, Any]], list[str]]:
        accepted: list[dict[str, Any]] = []
        errors: list[str] = []
        seen: set[str] = set()
        for index, record in enumerate(records):
            if not isinstance(record, dict):
                errors.append(f"INVALID_RECORD:{index}")
                continue
            identity = record.get(key)
            if not isinstance(identity, str) or not identity.strip():
                errors.append(f"MISSING_{key.upper()}:{index}")
                continue
            if identity in seen:
                errors.append(f"DUPLICATE_{key.upper()}:{identity}")
                continue
            seen.add(identity)
            accepted.append(dict(record))
        return accepted, errors

    def prepare_batch(self, products: Iterable[dict[str, Any]], apis: Iterable[dict[str, Any]]) -> dict[str, Any]:
        product_rows, product_errors = self._unique_records(products, "product_name")
        api_rows, api_errors = self._unique_records(apis, "api_id")
        errors = product_errors + api_errors
        return {
            "schema_version": "1.0.0", "provider": self.PROVIDER, "layer": self.LAYER,
            "products": product_rows, "apis": api_rows,
            "counts": {"products": len(product_rows), "apis": len(api_rows)},
            "validation_errors": errors, "ready_for_storage": not errors,
            "execution_performed": False, "product_api_relationships_inferred": False,
        }
