"""Read the shared Google directory snapshot. Filters can overlap."""
import json
from pathlib import Path

_INDEX = (Path(__file__).resolve().parents[4] / "global_ecosystem" / "google_ecosystem"
          / "google_official_data" / "google_products_folder_index.json")
_DIRECTORY = json.loads(_INDEX.read_text(encoding="utf-8"))
SOURCE_URL = _DIRECTORY["source_url"]
SOURCE_FILTERS = ("For all", "For business", "For developers")
PRODUCT_NAMES = [item["display_name"] for item in _DIRECTORY["products"]]
UNIQUE_PRODUCT_NAMES = tuple(dict.fromkeys(PRODUCT_NAMES))


def get_catalog():
    return {"source_url": SOURCE_URL, "filters": SOURCE_FILTERS,
            "products": list(UNIQUE_PRODUCT_NAMES), "count": len(UNIQUE_PRODUCT_NAMES),
            "api_status": "NOT_ASSESSED"}
