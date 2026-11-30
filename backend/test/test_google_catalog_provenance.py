"""Validate official Google catalogue provenance and honest API readiness states."""
import json
from pathlib import Path

from backend.global_ecosystem.google_ecosystem.runtime.service import GOOGLE_PRODUCTS
from backend.core.global_ecosystem.global_core_ecosystem.google.google_products_services.google_core_ecosystem.google.core_runtime import (
    GoogleCoreOfferingManager,
)
from backend.api.global_ecosystem.global_api_ecosystem.google.google_api_services.google_api_ecosystem.google.api_runtime import (
    GoogleAPIOfferingManager,
)


ROOT = Path(__file__).resolve().parents[2]
INDEX = ROOT / "backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/product_ecosystem_index.json"
OFFICIAL = ROOT / "backend/global_ecosystem/google_ecosystem/runtime/official_catalog.json"


def test_runtime_registry_and_product_index_have_identical_offering_ids():
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    assert len(GOOGLE_PRODUCTS) == 332
    assert {item["product_id"] for item in index["product_ecosystems"]} == set(GOOGLE_PRODUCTS)


def test_official_additions_have_source_and_provenance_fields():
    official = json.loads(OFFICIAL.read_text(encoding="utf-8"))
    assert len(official) == 203
    for offering_id, item in official.items():
        assert item["source_catalog"]
        assert item["source_url"].startswith("https://")
        assert item["detail_granularity"] == "SOURCE_CATALOG_SUMMARY"
        assert item["purpose"]
        assert item["when_to_use"]
        assert item["where_available"]
        assert item["how_accessed"]
        assert item["why_it_exists"]


def test_core_distinguishes_source_summaries_from_product_verified_details():
    new_product = GoogleCoreOfferingManager("google_access_approval").status()
    original_product = GoogleCoreOfferingManager("gmail").status()
    assert new_product["detail_status"] == "SOURCE_CATALOG_SUMMARY_NOT_PRODUCT_VERIFIED"
    assert original_product["detail_status"] == "DETAILS_PENDING"


def test_api_manager_keeps_unverified_products_in_discovery_review():
    status = GoogleAPIOfferingManager("google_access_approval").status()
    assert status["api_status"] == "API_DISCOVERY_REVIEW_REQUIRED"
    assert status["endpoint_inventory_status"] == "PENDING_DISCOVERY"
    assert status["endpoint_inventory"] == []
    assert status["live_connection_verified"] is False
