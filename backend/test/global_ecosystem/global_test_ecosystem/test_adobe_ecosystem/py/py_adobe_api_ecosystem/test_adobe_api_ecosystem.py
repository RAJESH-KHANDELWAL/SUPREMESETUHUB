from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.official_api_reference_catalog import API_NAMES, get_catalog

def test_adobe_api_catalog_is_unique_and_source_backed():
    items = get_catalog()
    assert len(API_NAMES) == 26 and len(set(API_NAMES)) == 26
    assert len(items) == 26
    assert all(x["vendor"] == "Adobe" and x["live_connection_verified"] is False and x["authentication_configured"] is False for x in items)

def test_adobe_api_contract_fixtures_exist():
    from pathlib import Path
    root = Path(__file__).resolve().parents[7] / "backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem"
    assert list(root.glob("*/api_contract.json"))
