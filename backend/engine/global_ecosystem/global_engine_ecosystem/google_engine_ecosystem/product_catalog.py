"""Validated read-only product ecosystem index for Google ENGINE."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

INDEX_PATH = Path(__file__).with_name("product_ecosystem_index.json")
_REQUIRED_TOP_LEVEL = {
    "schema_version",
    "provider",
    "layer",
    "layer_package_count",
    "product_ecosystems",
}
_REQUIRED_PRODUCT_FIELDS = {
    "product_id",
    "product_name",
    "folder",
    "path",
    "technical_mapping_status",
    "live_connection_verified",
}


def _validate_index(data: Any) -> dict[str, Any]:
    if not isinstance(data, dict):
        raise ValueError("ENGINE_PRODUCT_INDEX_MUST_BE_AN_OBJECT")
    missing = sorted(_REQUIRED_TOP_LEVEL - data.keys())
    if missing:
        raise ValueError(f"ENGINE_PRODUCT_INDEX_MISSING_FIELDS:{','.join(missing)}")
    if data["layer"] != "ENGINE":
        raise ValueError("UNEXPECTED_ECOSYSTEM_LAYER")
    if not isinstance(data["product_ecosystems"], list):
        raise ValueError("ENGINE_PRODUCT_ECOSYSTEMS_MUST_BE_A_LIST")
    if not isinstance(data["layer_package_count"], int) or data["layer_package_count"] < 0:
        raise ValueError("ENGINE_LAYER_PACKAGE_COUNT_MUST_BE_NON_NEGATIVE_INTEGER")
    rows = data["product_ecosystems"]
    if len(rows) != data["layer_package_count"]:
        raise ValueError("ENGINE_PRODUCT_INDEX_COUNT_MISMATCH")

    product_ids: set[str] = set()
    folders: set[str] = set()
    for position, row in enumerate(rows):
        if not isinstance(row, dict):
            raise ValueError(f"ENGINE_PRODUCT_ROW_MUST_BE_AN_OBJECT:{position}")
        missing_fields = sorted(_REQUIRED_PRODUCT_FIELDS - row.keys())
        if missing_fields:
            raise ValueError(
                f"ENGINE_PRODUCT_ROW_MISSING_FIELDS:{position}:{','.join(missing_fields)}"
            )
        product_id = row["product_id"]
        folder = row["folder"]
        if not isinstance(product_id, str) or not product_id.strip():
            raise ValueError(f"ENGINE_PRODUCT_ID_REQUIRED:{position}")
        if product_id in product_ids:
            raise ValueError(f"DUPLICATE_ENGINE_PRODUCT_ID:{product_id}")
        if not isinstance(folder, str) or not (
            folder.startswith("google_") and folder.endswith("_engine_ecosystem")
        ):
            raise ValueError(f"INVALID_ENGINE_PRODUCT_FOLDER:{position}")
        if folder in folders:
            raise ValueError(f"DUPLICATE_ENGINE_PRODUCT_FOLDER:{folder}")
        if not isinstance(row["technical_mapping_status"], str) or not row["technical_mapping_status"].strip():
            raise ValueError(f"ENGINE_TECHNICAL_MAPPING_STATUS_REQUIRED:{product_id}")
        if not isinstance(row["live_connection_verified"], bool):
            raise ValueError(f"ENGINE_LIVE_CONNECTION_FLAG_MUST_BE_BOOLEAN:{product_id}")
        product_ids.add(product_id)
        folders.add(folder)
    return data


def load_index() -> dict[str, Any]:
    with INDEX_PATH.open("r", encoding="utf-8") as stream:
        data = json.load(stream)
    return _validate_index(data)


def list_products(status: str | None = None) -> list[dict[str, Any]]:
    rows = load_index()["product_ecosystems"]
    return [
        row for row in rows
        if status is None or row["technical_mapping_status"] == status
    ]


def get_product(product_id: str) -> dict[str, Any] | None:
    if not isinstance(product_id, str) or not product_id.strip():
        raise ValueError("VALID_ENGINE_PRODUCT_ID_REQUIRED")
    normalized = product_id.strip()
    return next(
        (row for row in load_index()["product_ecosystems"] if row["product_id"] == normalized),
        None,
    )
