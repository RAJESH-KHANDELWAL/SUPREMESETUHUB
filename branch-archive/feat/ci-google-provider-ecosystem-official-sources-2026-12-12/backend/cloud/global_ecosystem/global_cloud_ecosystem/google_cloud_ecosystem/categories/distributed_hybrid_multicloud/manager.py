"""Read-only manager for the Distributed, hybrid, and multicloud Google Cloud category."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any
ROOT = Path(__file__).resolve().parent
CATEGORY_ID = "distributed_hybrid_multicloud"
def load_category() -> dict[str, Any]:
    with (ROOT / "catalog.json").open("r", encoding="utf-8") as stream:
        return json.load(stream)
def status() -> dict[str, Any]:
    data = load_category()
    return {"provider":"Google Cloud","layer":"CLOUD","category_id":CATEGORY_ID,"category_name":data["category_name"],"product_count":data["product_count"],"live_connection_verified":False}
def list_products() -> list[dict[str, str]]:
    return list(load_category()["products"])
