"""Registry of the 132 Google products currently classified documentation-only.

Each entry is an explicit, evidence-gated product execution boundary. The
provider-specific transport is injected by the host application; this module
does not invent endpoints, OAuth scopes, credentials, or live connectivity.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Callable

from .product_engine_registry import get_product_engine

ROOT = Path(__file__).resolve().parent
MATRIX_PATH = ROOT / "product_engine_mapping_matrix.json"
INDEX_PATH = ROOT / "product_ecosystem_index.json"
DOCUMENTATION_ONLY = "DOCUMENTATION_ONLY_NO_RUNTIME_ADAPTER_CLAIMED"
Handler = Callable[[str, dict[str, Any]], Any]


def _load(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as stream:
        value = json.load(stream)
    if not isinstance(value, dict):
        raise ValueError(f"GOOGLE_ENGINE_CATALOG_OBJECT_REQUIRED:{path.name}")
    return value


def list_documented_product_adapters() -> list[dict[str, str]]:
    """Return exactly the products whose matrix status is documentation-only."""
    matrix = _load(MATRIX_PATH)
    index = _load(INDEX_PATH)
    rows = matrix.get("packages")
    products = index.get("product_ecosystems")
    if not isinstance(rows, list) or not isinstance(products, list):
        raise ValueError("GOOGLE_ENGINE_CATALOG_LISTS_REQUIRED")
    by_folder = {row.get("folder"): row for row in products if isinstance(row, dict)}
    adapters = []
    seen = set()
    for row in rows:
        if not isinstance(row, dict) or row.get("engine_implementation_status") != DOCUMENTATION_ONLY:
            continue
        folder = row.get("package")
        product = by_folder.get(folder)
        if not isinstance(product, dict):
            raise ValueError(f"GOOGLE_ENGINE_PRODUCT_INDEX_ROW_MISSING:{folder}")
        product_id = product.get("product_id")
        if not isinstance(product_id, str) or product_id in seen:
            raise ValueError(f"GOOGLE_ENGINE_DUPLICATE_OR_INVALID_PRODUCT_ID:{product_id}")
        seen.add(product_id)
        adapters.append({
            "product_id": product_id,
            "product_name": product.get("product_name", product_id),
            "folder": folder,
            "mapping_status": row.get("mapping_status", "NOT_YET_VERIFIED"),
            "implementation_status": DOCUMENTATION_ONLY,
        })
    if len(adapters) != 132:
        raise ValueError(f"GOOGLE_ENGINE_DOCUMENTATION_ONLY_COUNT_MISMATCH:{len(adapters)}")
    return adapters


def get_documented_product_adapter(
    product_id: str,
    handler: Handler | None = None,
):
    """Resolve one of the 132 products to its evidence-gated execution boundary."""
    if not isinstance(product_id, str) or not product_id.strip():
        raise ValueError("GOOGLE_ENGINE_PRODUCT_ID_REQUIRED")
    allowed = {row["product_id"] for row in list_documented_product_adapters()}
    normalized = product_id.strip()
    if normalized not in allowed:
        raise KeyError(f"NOT_A_DOCUMENTATION_ONLY_GOOGLE_PRODUCT:{normalized}")
    return get_product_engine(normalized, handler)



def get_documented_product_adapter_for_package(
    package_name: str,
    handler: Handler | None = None,
):
    """Resolve a documentation-only product adapter by its package folder."""
    if not isinstance(package_name, str) or not package_name.strip():
        raise ValueError("GOOGLE_ENGINE_PACKAGE_NAME_REQUIRED")
    matches = [
        row for row in list_documented_product_adapters()
        if row["folder"] == package_name.strip()
    ]
    if len(matches) != 1:
        raise KeyError(f"GOOGLE_ENGINE_DOCUMENTED_PACKAGE_NOT_UNIQUE:{package_name}")
    return get_documented_product_adapter(matches[0]["product_id"], handler)

def health_all() -> list[dict[str, Any]]:
    """Return configuration health for all 132 adapters without network probes."""
    return [
        get_documented_product_adapter(row["product_id"]).health()
        for row in list_documented_product_adapters()
    ]
