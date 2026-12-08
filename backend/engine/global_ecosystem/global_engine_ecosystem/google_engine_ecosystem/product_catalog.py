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
    "official_directory_match_count",
    "canonical_core_product_count",
    "supplemental_engine_namespace_count",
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
    if not isinstance(data["schema_version"], str) or not data["schema_version"].strip():
        raise ValueError("ENGINE_PRODUCT_INDEX_SCHEMA_VERSION_REQUIRED")
    if data["provider"] != "Google":
        raise ValueError("UNEXPECTED_ENGINE_PRODUCT_INDEX_PROVIDER")
    if data["layer"] != "ENGINE":
        raise ValueError("UNEXPECTED_ECOSYSTEM_LAYER")
    directory_count = data["official_directory_match_count"]
    if not isinstance(directory_count, int) or isinstance(directory_count, bool) or directory_count < 0:
        raise ValueError("ENGINE_OFFICIAL_DIRECTORY_MATCH_COUNT_MUST_BE_NON_NEGATIVE_INTEGER")
    if not isinstance(data["product_ecosystems"], list):
        raise ValueError("ENGINE_PRODUCT_ECOSYSTEMS_MUST_BE_A_LIST")
    if (
        not isinstance(data["layer_package_count"], int)
        or isinstance(data["layer_package_count"], bool)
        or data["layer_package_count"] < 0
    ):
        raise ValueError("ENGINE_LAYER_PACKAGE_COUNT_MUST_BE_NON_NEGATIVE_INTEGER")
    rows = data["product_ecosystems"]
    if directory_count > data["layer_package_count"]:
        raise ValueError("ENGINE_OFFICIAL_DIRECTORY_MATCH_COUNT_EXCEEDS_PACKAGE_COUNT")
    if len(rows) != data["layer_package_count"]:
        raise ValueError("ENGINE_PRODUCT_INDEX_COUNT_MISMATCH")
    for count_field in ("canonical_core_product_count", "supplemental_engine_namespace_count"):
        count_value = data[count_field]
        if not isinstance(count_value, int) or isinstance(count_value, bool) or count_value < 0:
            raise ValueError(f"ENGINE_{count_field.upper()}_MUST_BE_NON_NEGATIVE_INTEGER")

    product_ids: set[str] = set()
    folders: set[str] = set()
    supplemental_count = 0
    for position, row in enumerate(rows):
        if not isinstance(row, dict):
            raise ValueError(f"ENGINE_PRODUCT_ROW_MUST_BE_AN_OBJECT:{position}")
        missing_fields = sorted(_REQUIRED_PRODUCT_FIELDS - row.keys())
        if missing_fields:
            raise ValueError(
                f"ENGINE_PRODUCT_ROW_MISSING_FIELDS:{position}:{','.join(missing_fields)}"
            )
        product_id = row["product_id"]
        product_name = row["product_name"]
        folder = row["folder"]
        path = row["path"]
        if not isinstance(product_id, str) or not product_id.strip() or product_id != product_id.strip():
            raise ValueError(f"ENGINE_PRODUCT_ID_REQUIRED:{position}")
        if not isinstance(product_name, str) or not product_name.strip():
            raise ValueError(f"ENGINE_PRODUCT_NAME_REQUIRED:{position}")
        if not isinstance(path, str) or not path.strip():
            raise ValueError(f"ENGINE_PRODUCT_PATH_REQUIRED:{position}")
        if product_id in product_ids:
            raise ValueError(f"DUPLICATE_ENGINE_PRODUCT_ID:{product_id}")
        if not isinstance(folder, str) or not (
            folder.isascii()
            and folder.islower()
            and folder.startswith("google_")
            and folder.endswith("_engine_ecosystem")
            and folder.replace("_", "").isalnum()
        ):
            raise ValueError(f"INVALID_ENGINE_PRODUCT_FOLDER:{position}")
        expected_path = (
            "backend/engine/global_ecosystem/global_engine_ecosystem/"
            f"google_engine_ecosystem/{folder}"
        )
        if path != expected_path:
            raise ValueError(f"ENGINE_PRODUCT_PATH_FOLDER_MISMATCH:{product_id}")
        if folder in folders:
            raise ValueError(f"DUPLICATE_ENGINE_PRODUCT_FOLDER:{folder}")
        allowed_mapping_statuses = {
            "NOT_YET_VERIFIED",
            "OFFICIAL_TECHNICAL_EVIDENCE_FOUND",
            "REPOSITORY_CONTRACT_ONLY",
            "LIVE_INTEGRATION_VERIFIED",
            "NO_PUBLIC_API_DOCUMENTED",
            "PRODUCT_RETIRED_OR_MERGED",
        }
        mapping_status = row["technical_mapping_status"]
        if not isinstance(mapping_status, str) or mapping_status not in allowed_mapping_statuses:
            raise ValueError(f"INVALID_ENGINE_TECHNICAL_MAPPING_STATUS:{product_id}")
        if not isinstance(row["live_connection_verified"], bool):
            raise ValueError(f"ENGINE_LIVE_CONNECTION_FLAG_MUST_BE_BOOLEAN:{product_id}")
        if (
            mapping_status == "LIVE_INTEGRATION_VERIFIED"
            and row["live_connection_verified"] is not True
        ):
            raise ValueError(f"ENGINE_LIVE_MAPPING_STATUS_REQUIRES_VERIFIED_CONNECTION:{product_id}")
        if (
            row["live_connection_verified"] is True
            and mapping_status != "LIVE_INTEGRATION_VERIFIED"
        ):
            raise ValueError(f"ENGINE_LIVE_CONNECTION_STATUS_MISMATCH:{product_id}")
        inventory_class = row.get("inventory_class")
        if inventory_class == "SUPPLEMENTAL_ENGINE_NAMESPACE":
            supplemental_count += 1
            if not product_id.startswith("engine_extension_"):
                raise ValueError(f"INVALID_ENGINE_SUPPLEMENTAL_PRODUCT_ID:{product_id}")
        elif inventory_class is not None:
            raise ValueError(f"INVALID_ENGINE_INVENTORY_CLASS:{product_id}")
        elif product_id.startswith("engine_extension_"):
            raise ValueError(f"ENGINE_SUPPLEMENTAL_PRODUCT_MISSING_CLASSIFICATION:{product_id}")
        product_ids.add(product_id)
        folders.add(folder)

    if supplemental_count != data["supplemental_engine_namespace_count"]:
        raise ValueError("ENGINE_SUPPLEMENTAL_NAMESPACE_COUNT_MISMATCH")
    canonical_count = len(rows) - supplemental_count
    if canonical_count != data["canonical_core_product_count"]:
        raise ValueError("ENGINE_CANONICAL_CORE_PRODUCT_COUNT_MISMATCH")
    if canonical_count + supplemental_count != data["layer_package_count"]:
        raise ValueError("ENGINE_INVENTORY_CLASS_COUNTS_DO_NOT_RECONCILE")
    return data


def load_index() -> dict[str, Any]:
    with INDEX_PATH.open("r", encoding="utf-8") as stream:
        data = json.load(stream)
    return _validate_index(data)


_ALLOWED_MAPPING_STATUSES = {
    "NOT_YET_VERIFIED",
    "OFFICIAL_TECHNICAL_EVIDENCE_FOUND",
    "REPOSITORY_CONTRACT_ONLY",
    "LIVE_INTEGRATION_VERIFIED",
    "NO_PUBLIC_API_DOCUMENTED",
    "PRODUCT_RETIRED_OR_MERGED",
}


def list_products(status: str | None = None) -> list[dict[str, Any]]:
    if status is not None and (
        not isinstance(status, str) or status not in _ALLOWED_MAPPING_STATUSES
    ):
        raise ValueError("INVALID_ENGINE_TECHNICAL_MAPPING_STATUS")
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
