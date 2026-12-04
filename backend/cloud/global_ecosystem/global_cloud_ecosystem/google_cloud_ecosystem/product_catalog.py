"""Read-only product ecosystem index for Google Cloud."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any
INDEX_PATH = Path(__file__).with_name("product_ecosystem_index.json")
def load_index() -> dict[str, Any]:
    with INDEX_PATH.open("r", encoding="utf-8") as stream:
        data = json.load(stream)
    if data.get("layer") != "CLOUD":
        raise ValueError("Unexpected ecosystem layer")
    return data
def list_products(category: str | None = None) -> list[dict[str, Any]]:
    rows = load_index()["product_ecosystems"]
    return [row for row in rows if category is None or row["category"] == category]
def get_product(product_id: str) -> dict[str, Any] | None:
    return next((row for row in load_index()["product_ecosystems"] if row["product_id"] == product_id), None)
