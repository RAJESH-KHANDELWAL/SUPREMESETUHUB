"""Cloudflare CORE inventory manager. Offline metadata only."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
INVENTORY = ROOT / "cloudflare_product_inventory.json"

def load_inventory() -> dict:
    return json.loads(INVENTORY.read_text(encoding="utf-8"))

def list_products(domain: str | None = None) -> list[dict]:
    rows = load_inventory()["products"]
    return [row for row in rows if domain is None or row["domain"] == domain]

def get_product(product_id: str) -> dict | None:
    return next((row for row in load_inventory()["products"] if row["id"] == product_id), None)

if __name__ == "__main__":
    data = load_inventory()
    print(json.dumps({"provider": data["provider"], "product_count": len(data["products"]), "mode": "offline_metadata"}, indent=2))
