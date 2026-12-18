"""Read-only accessors for the Google Cloud official documentation snapshot."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
CATALOG_PATH = ROOT / "catalog.json"

def load_catalog() -> dict[str, Any]:
    with CATALOG_PATH.open("r", encoding="utf-8") as stream:
        return json.load(stream)

def list_categories() -> list[dict[str, Any]]:
    return [
        {key: value for key, value in category.items() if key != "products"}
        for category in load_catalog()["categories"]
    ]

def list_products(category: str | None = None) -> list[dict[str, str]]:
    catalog = load_catalog()
    products = catalog["products"]
    if category is not None:
        products = [item for item in products if item["category"] == category]
    return list(products)
