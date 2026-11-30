"""Contract tests for every entry in the expanded official Google offering registry.

The same registry drives the Core and API nested manager package inventories.
"""
from __future__ import annotations

import importlib
import json
from pathlib import Path

from backend.global_ecosystem.google_ecosystem.runtime.service import GOOGLE_PRODUCTS


REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
CORE_GOOGLE = (
    "backend.core.global_ecosystem.global_core_ecosystem.google."
    "google_products_services.google_core_ecosystem.google"
)
API_GOOGLE = (
    "backend.api.global_ecosystem.global_api_ecosystem.google."
    "google_api_services.google_api_ecosystem.google"
)
CORE_OFFERINGS_JSON = (
    REPOSITORY_ROOT / "backend/core/global_ecosystem/global_core_ecosystem/"
    "google/google_products_services/google_core_ecosystem/google/offerings.json"
)
API_OFFERINGS_JSON = (
    REPOSITORY_ROOT / "backend/api/global_ecosystem/global_api_ecosystem/"
    "google/google_api_services/google_api_ecosystem/google/offerings.json"
)


def test_all_registered_google_offerings_have_core_and_api_managers():
    core_inventory = json.loads(CORE_OFFERINGS_JSON.read_text(encoding="utf-8"))
    api_inventory = json.loads(API_OFFERINGS_JSON.read_text(encoding="utf-8"))
    expected = set(GOOGLE_PRODUCTS)
    assert {item["product_id"] for item in core_inventory["product_ecosystems"]} == expected
    assert {item["product_id"] for item in api_inventory["product_ecosystems"]} == expected

    for offering_id in sorted(expected):
        core_module = importlib.import_module(
            f"{CORE_GOOGLE}.{offering_id}.core_ecosystem.manager"
        )
        api_module = importlib.import_module(
            f"{API_GOOGLE}.{offering_id}.api_ecosystem.manager"
        )
        core_manager = core_module.get_manager()
        api_manager = api_module.get_manager()
        core_status = core_manager.status()
        api_status = api_manager.status()

        assert core_status["offering_id"] == offering_id
        assert core_status["layer"] == "CORE"
        assert api_status["offering_id"] == offering_id
        assert api_status["layer"] == "API"
        assert api_status["live_connection_verified"] is False
        assert (Path(core_module.__file__).parent / "manager.php").is_file()
        assert (Path(api_module.__file__).parent / "manager.php").is_file()


def test_products_without_public_apis_are_not_given_fake_endpoints():
    for offering_id, product in GOOGLE_PRODUCTS.items():
        if product.get("api") is None:
            module = importlib.import_module(
                f"{API_GOOGLE}.{offering_id}.api_ecosystem.manager"
            )
            status = module.get_manager().status()
            assert status["api_status"] in {
                "NO_PUBLIC_API_DECLARED", "SDK_INTEGRATION_ONLY",
                "API_DISCOVERY_REVIEW_REQUIRED", "DISCONTINUED", "REPLACED",
            }
            assert status["endpoint_inventory"] == []
