"""Offline Google API catalog shared by the Python and PHP managers."""
import json
from pathlib import Path


def _load_products():
    path = Path(__file__).with_name("product_ecosystem_index.json")
    index = json.loads(path.read_text(encoding="utf-8"))
    rows = index["product_ecosystems"]
    if index["provider"] != "google" or not rows or len(rows) != index["source_offering_count"]:
        raise ValueError("Invalid Google API inventory")
    for key in ("product_id", "api_folder"):
        if len({row[key] for row in rows}) != len(rows):
            raise ValueError(f"Duplicate Google API {key}")
    return rows


GOOGLE_API_PRODUCTS = _load_products()
__all__ = ["GOOGLE_API_PRODUCTS"]
