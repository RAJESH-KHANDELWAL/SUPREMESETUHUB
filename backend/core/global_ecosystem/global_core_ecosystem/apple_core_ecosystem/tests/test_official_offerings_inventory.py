"""Tests for the broad Apple official offerings inventory."""
import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
OFFERINGS = ROOT / "apple_official_offerings_core_ecosystem" / "official_offerings_inventory.json"

def test_official_offerings_inventory_is_broad_and_well_classified():
    data = json.loads(OFFERINGS.read_text(encoding="utf-8"))
    assert data["provider"] == "apple"
    assert data["category_count"] == len(data["categories"])
    assert data["offering_count"] == sum(len(c["items"]) for c in data["categories"])
    assert data["category_count"] >= 10
    assert data["offering_count"] >= 80
    ids = [item["id"] for category in data["categories"] for item in category["items"]]
    assert len(ids) == len(set(ids))
    assert all(item["name"] and item["kind"] for c in data["categories"] for item in c["items"])
    official_apple_hosts = {"www.apple.com", "apple.com", "developer.apple.com", "business.apple.com", "ads.apple.com", "support.apple.com"}
    assert all(urlparse(url).scheme == "https" and urlparse(url).hostname in official_apple_hosts for url in data["sources"])

def test_hardware_platforms_services_and_business_are_separate_domains():
    data = json.loads(OFFERINGS.read_text(encoding="utf-8"))
    ids = {category["id"] for category in data["categories"]}
    assert {"hardware_products", "operating_systems", "consumer_services", "business_enterprise", "education", "developer_tools"} <= ids
    offerings = {item["id"] for category in data["categories"] for item in category["items"]}
    assert {"apple_business", "apple_business_app", "apple_business_blueprints", "apple_business_email_calendar_directory"} <= offerings
    assert not {"apple_business_manager", "apple_business_essentials", "apple_business_connect"} & offerings
