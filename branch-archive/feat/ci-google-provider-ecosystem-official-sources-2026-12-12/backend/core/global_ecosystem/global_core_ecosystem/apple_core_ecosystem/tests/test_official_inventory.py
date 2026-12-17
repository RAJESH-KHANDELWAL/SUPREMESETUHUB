"""Tests for the Apple official developer-technology inventory."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "apple_core_registry_core_ecosystem" / "official_inventory.json"

def test_official_inventory_has_unique_items_and_sources():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    assert data["provider"] == "apple"
    assert data["source"] == "https://developer.apple.com/technologies/"
    assert len(data["categories"]) >= 6
    ids = [item[0] for category in data["categories"] for item in category["items"]]
    assert len(ids) == len(set(ids))
    assert len(ids) >= 50
    assert all(len(item) == 3 for category in data["categories"] for item in category["items"])
