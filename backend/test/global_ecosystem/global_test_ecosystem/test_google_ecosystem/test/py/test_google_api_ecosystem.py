"""Python regression tests for the Google API ecosystem manager."""
from backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem.manager import get_manager


def test_google_api_manager_reports_api_layer_without_live_claims():
    manager = get_manager()
    status = manager.status()
    assert status["provider"] == "Google"
    assert status["layer"] == "API"
    assert status["live_connection_verified"] is False
    assert status["api_calls_performed"] == 0


def test_google_api_manager_catalog_is_consistent():
    manager = get_manager()
    products = manager.list_products()
    apis = manager.list_apis()
    assert products["success"] is True
    assert products["count"] == len(products["products"])
    assert apis["success"] is True


def test_google_api_manager_rejects_unknown_api():
    assert get_manager().get_api("unknown-google-api") is None
