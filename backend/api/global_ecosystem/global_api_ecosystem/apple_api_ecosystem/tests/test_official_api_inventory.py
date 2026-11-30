"""Tests for Apple API versus SDK/protocol classification."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "official_api_inventory.json"

def test_api_inventory_classifies_transport_and_integration_kind():
    data = json.loads(INVENTORY.read_text(encoding="utf-8"))
    assert data["provider"] == "apple"
    entries = data["entries"]
    assert len(entries) >= 10
    assert len({item["id"] for item in entries}) == len(entries)
    by_id = {item["id"]: item for item in entries}
    assert by_id["weatherkit"]["kind"] == "REST_API"
    assert by_id["apple_maps_server"]["kind"] == "REST_API"
    assert by_id["storekit"]["kind"] == "CLIENT_FRAMEWORK"
    assert by_id["apple_pay"]["kind"] == "PLATFORM_SDK_AND_PAYMENT_INTEGRATION"
    assert all(item["official_docs"].startswith("https://developer.apple.com/") for item in entries)
