"""Read-only manager for a Google Cloud documentation category."""
from __future__ import annotations
import json
from pathlib import Path

CATALOG_PATH = Path(__file__).with_name("catalog.json")

def load_catalog() -> dict:
    return json.loads(CATALOG_PATH.read_text(encoding="utf-8"))

def status() -> dict:
    data = load_catalog()
    products = data.get("products", [])
    return {
        "provider": data.get("provider", "Google Cloud"),
        "category_id": data.get("category_id"),
        "category_name": data.get("category_name"),
        "product_count": len(products),
        "source_url": data.get("source_url"),
        "live_connection_verified": False,
        "provisioning_enabled": False,
    }

if __name__ == "__main__":
    print(json.dumps(status(), indent=2, ensure_ascii=False))
