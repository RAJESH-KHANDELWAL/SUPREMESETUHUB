"""Shared, evidence-gated execution boundary for all Google ENGINE products.

This registry makes every catalogued namespace addressable without pretending
that documentation-only, retired, or no-public-API products have live adapters.
Product handlers are injected by the host; credentials and network clients stay
outside this package.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Callable

ROOT = Path(__file__).resolve().parent
INDEX_PATH = ROOT / "product_ecosystem_index.json"
MATRIX_PATH = ROOT / "product_engine_mapping_matrix.json"
Handler = Callable[[str, dict[str, Any]], Any]


def _load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as stream:
        value = json.load(stream)
    if not isinstance(value, dict):
        raise ValueError(f"GOOGLE_ENGINE_INVALID_JSON_OBJECT:{path.name}")
    return value


def _catalogs() -> tuple[dict[str, dict[str, Any]], dict[str, dict[str, Any]]]:
    index = _load_json(INDEX_PATH)
    matrix = _load_json(MATRIX_PATH)
    products = index.get("product_ecosystems")
    mappings = matrix.get("packages")
    if not isinstance(products, list) or not isinstance(mappings, list):
        raise ValueError("GOOGLE_ENGINE_CATALOG_LISTS_REQUIRED")
    by_id: dict[str, dict[str, Any]] = {}
    mapping_by_folder: dict[str, dict[str, Any]] = {}
    for row in products:
        if not isinstance(row, dict) or not isinstance(row.get("product_id"), str):
            raise ValueError("GOOGLE_ENGINE_INVALID_PRODUCT_INDEX_ROW")
        product_id = row["product_id"]
        if product_id in by_id:
            raise ValueError(f"GOOGLE_ENGINE_DUPLICATE_PRODUCT_ID:{product_id}")
        by_id[product_id] = row
    for row in mappings:
        if not isinstance(row, dict) or not isinstance(row.get("package"), str):
            raise ValueError("GOOGLE_ENGINE_INVALID_MAPPING_ROW")
        package = row["package"]
        if package in mapping_by_folder:
            raise ValueError(f"GOOGLE_ENGINE_DUPLICATE_MAPPING_PACKAGE:{package}")
        mapping_by_folder[package] = row
    if len(by_id) != index.get("layer_package_count"):
        raise ValueError("GOOGLE_ENGINE_PRODUCT_INDEX_COUNT_MISMATCH")
    if set(row["folder"] for row in by_id.values()) != set(mapping_by_folder):
        raise ValueError("GOOGLE_ENGINE_INDEX_MATRIX_PARITY_MISMATCH")
    return by_id, mapping_by_folder


class GoogleProductEngine:
    """One catalog-backed execution boundary for a single Google product."""

    provider = "Google"
    layer = "ENGINE"

    def __init__(self, product: dict[str, Any], mapping: dict[str, Any], handler: Handler | None = None):
        self.product = dict(product)
        self.mapping = dict(mapping)
        self._handler = handler

    @property
    def capabilities(self) -> tuple[str, ...]:
        values = self.mapping.get("engine_capabilities", [])
        return tuple(value for value in values if isinstance(value, str))

    def health(self) -> dict[str, Any]:
        configured = callable(self._handler)
        supported = bool(self.capabilities)
        status = (
            "NO_DOCUMENTED_CAPABILITIES"
            if not supported
            else "READY" if configured else "NOT_CONFIGURED"
        )
        return {
            "provider": self.provider,
            "layer": self.layer,
            "product_id": self.product["product_id"],
            "product_name": self.product["product_name"],
            "mapping_status": self.mapping.get("mapping_status"),
            "implementation_status": self.mapping.get("engine_implementation_status", "NOT_CONFIGURED"),
            "status": status,
            "handler_configured": configured,
            "supported_capabilities": list(self.capabilities),
            "live_connection_verified": False,
        }

    def execute(self, capability: str, payload: dict[str, Any] | None = None) -> Any:
        if not isinstance(capability, str) or not capability.strip():
            raise ValueError("GOOGLE_ENGINE_CAPABILITY_REQUIRED")
        if capability not in self.capabilities:
            raise ValueError(f"UNSUPPORTED_GOOGLE_PRODUCT_CAPABILITY:{capability}")
        if not isinstance(payload, (dict, type(None))):
            raise ValueError("GOOGLE_ENGINE_PAYLOAD_MUST_BE_OBJECT")
        if not callable(self._handler):
            raise RuntimeError("GOOGLE_PRODUCT_ENGINE_HANDLER_NOT_CONFIGURED")
        return self._handler(capability, dict(payload or {}))


def get_product_engine(product_id: str, handler: Handler | None = None) -> GoogleProductEngine:
    if not isinstance(product_id, str) or not product_id.strip():
        raise ValueError("GOOGLE_ENGINE_PRODUCT_ID_REQUIRED")
    products, mappings = _catalogs()
    product = products.get(product_id.strip())
    if product is None:
        raise KeyError(f"UNKNOWN_GOOGLE_ENGINE_PRODUCT:{product_id}")
    mapping = mappings[product["folder"]]
    return GoogleProductEngine(product, mapping, handler)


def list_product_engines() -> list[dict[str, Any]]:
    products, mappings = _catalogs()
    return [
        {
            "product_id": row["product_id"],
            "product_name": row["product_name"],
            "folder": row["folder"],
            "mapping_status": mappings[row["folder"]].get("mapping_status"),
            "implementation_status": mappings[row["folder"]].get("engine_implementation_status", "NOT_CONFIGURED"),
            "capability_count": len(mappings[row["folder"]].get("engine_capabilities", [])),
            "execution_status": (
                "NOT_CONFIGURED"
                if mappings[row["folder"]].get("engine_capabilities", [])
                else "NO_DOCUMENTED_CAPABILITIES"
            ),
            "live_connection_verified": False,
        }
        for row in products.values()
    ]
