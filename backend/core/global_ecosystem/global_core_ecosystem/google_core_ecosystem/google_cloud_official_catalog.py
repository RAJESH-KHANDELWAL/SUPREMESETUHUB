"""Google Cloud documentation quick reference, shared with PHP."""
import json
from pathlib import Path

_PATH = Path(__file__).parent / "google_cloud_core_ecosystem" / "documentation_reference.json"
_CATALOG = json.loads(_PATH.read_text(encoding="utf-8"))
SOURCE_URL = _CATALOG["source_url"]
SOURCE_UPDATED = _CATALOG["source_updated"]
PRODUCT_NAMES = _CATALOG["products"]


def get_catalog():
    return {**_CATALOG, "products": list(PRODUCT_NAMES), "count": len(PRODUCT_NAMES)}
