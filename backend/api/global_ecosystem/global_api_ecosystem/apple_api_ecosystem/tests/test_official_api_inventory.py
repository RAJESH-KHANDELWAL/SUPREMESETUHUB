"""Tests for Apple API versus SDK/protocol classification and folder parity."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INVENTORY = ROOT / "official_api_inventory.json"

def test_api_inventory_classifies_transport_and_integration_kind():
    data = json.loads(INVENTORY.read_text(encoding="utf-8"))
    assert data["provider"] == "apple"
    entries = data["entries"]
    assert len(entries) >= 42
    assert len({item["id"] for item in entries}) == len(entries)
    by_id = {item["id"]: item for item in entries}
    assert by_id["weatherkit"]["kind"] == "REST_API"
    assert by_id["apple_maps_server"]["kind"] == "REST_API"
    assert by_id["storekit"]["kind"] == "CLIENT_FRAMEWORK"
    assert by_id["apple_pay"]["kind"] == "PLATFORM_SDK_AND_PAYMENT_INTEGRATION"
    assert by_id["healthkit"]["kind"] == "CLIENT_FRAMEWORK"
    assert by_id["apple_business"]["kind"] == "REST_API"
    assert by_id["apple_school_manager"]["kind"] == "REST_API"
    assert by_id["apple_school_roster"]["kind"] == "REST_API"
    assert by_id["apple_music_api"]["kind"] == "REST_API"
    assert by_id["musickit"]["kind"] == "CLIENT_FRAMEWORK_AND_WEB_SDK"
    assert by_id["foundation_models"]["kind"] == "CLIENT_FRAMEWORK"
    assert by_id["app_intents"]["kind"] == "CLIENT_FRAMEWORK"
    assert all(item["official_docs"].startswith("https://developer.apple.com/") for item in entries)

def test_every_api_or_sdk_family_has_python_and_php_managers():
    for item in json.loads(INVENTORY.read_text(encoding="utf-8"))["entries"]:
        folder = ROOT / item["folder"]
        assert (folder / "manager.py").is_file(), item["id"]
        assert (folder / "manager.php").is_file(), item["id"]
