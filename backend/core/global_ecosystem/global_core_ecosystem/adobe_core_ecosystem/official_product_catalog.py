"""Adobe global product catalog view backed by the canonical JSON snapshot.

The JSON file is the single source of truth. This module deliberately avoids a
second hand-maintained product-name list that can drift from the dated snapshot.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

CATALOG_PATH = Path(__file__).with_name("adobe_global_product_catalog.json")
_CATALOG: dict[str, Any] = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))

SOURCE_URL = _CATALOG["source_url"]
SOURCE_SCOPE = "Adobe official global product catalog"
SOURCE_DISPLAYED_RESULT_COUNT = _CATALOG["displayed_result_count"]
CATALOGUE_SNAPSHOT_DATE = _CATALOG["retrieved_on"]
PRODUCT_NAMES = tuple(entry["name"] for entry in _CATALOG["entries"])


def get_catalog() -> tuple[dict[str, Any], ...]:
    """Return records from the canonical JSON snapshot."""
    return tuple({
        "name": entry["name"],
        "vendor": "Adobe",
        "source_url": entry["source_url"],
        "catalogue_snapshot_date": CATALOGUE_SNAPSHOT_DATE,
        "api_status": entry.get("api_status", "not_assessed").upper(),
    } for entry in _CATALOG["entries"])
