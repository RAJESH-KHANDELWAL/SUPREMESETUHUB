from pathlib import Path
import io
import json

import pytest

from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.official_api_reference_catalog import API_NAMES, get_catalog
from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.shared.auth import (
    AdobeOAuthError,
    AdobeOAuthServerToServerTokenProvider,
    oauth_readiness,
)
from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.shared.client import AdobeApiClient
from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.shared.pagination import iter_pages
from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.shared.retry import RetryPolicy

API_ROOT = Path(__file__).resolve().parents[6] / "backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem"
EXPECTED_COUNTS = {
    "adobe_analytics_api_ecosystem": 7,
    "adobe_acrobat_sign_api_ecosystem": 26,
    "adobe_commerce_api_ecosystem": 13,
    "adobe_creative_cloud_assets_api_ecosystem": 49,
    "adobe_experience_platform_api_ecosystem": 10,
    "adobe_firefly_services_api_ecosystem": 7,
    "adobe_oauth_identity_ecosystem": 1,
    "adobe_pdf_services_api_ecosystem": 9,
    "adobe_video_frameio_api_ecosystem": 40,
    "adobe_stock_api_ecosystem": 14,
}
EXPECTED_FAMILIES = set(EXPECTED_COUNTS)


class _StaticTokenProvider:
    def get_access_token(self) -> str:
        return "offline-test-token"


def test_adobe_api_catalog_is_unique_and_source_backed():
    items = get_catalog()
    assert len(API_NAMES) == 26 and len(set(API_NAMES)) == 26
    assert len(items) == 26
    assert all(item["vendor"] == "Adobe" and item["live_connection_verified"] is False and item["authentication_configured"] is False for item in items)
    assert all(item["source_url"].startswith("https://developer.adobe.com/") for item in items)


def test_only_canonical_api_families_provider_registry_and_shared_package_are_directories():
    actual = {path.name for path in API_ROOT.iterdir() if path.is_dir() and path.name != "__pycache__"}
    assert actual == EXPECTED_FAMILIES | {"adobe_provider_api_ecosystem", "shared"}


def test_all_ten_family_contracts_have_audited_partial_catalogs():
    contracts = list(API_ROOT.glob("*/api_contract.json"))
    assert len(contracts) == 10
    observed = {}
    for contract_path in contracts:
        contract = json.loads(contract_path.read_text(encoding="utf-8"))
        family = contract_path.parent.name
        observed[family] = len(contract["endpoint_catalog"])
        assert contract["provider"] == "adobe"
        assert contract["status"] == "OFFICIAL_ENDPOINT_CATALOG_PARTIAL_ACCOUNT_ENTITLEMENT_PENDING"
        assert observed[family] == EXPECTED_COUNTS[family]
        audit = contract["catalog_audit"]
        assert audit["endpoint_count"] == observed[family]
        assert audit["completeness"] == "PARTIAL_NOT_FULL_REFERENCE_ENUMERATION"
        assert audit["account_entitlement_verified"] is False
        assert audit["live_connection_verified"] is False
        assert contract["live_connection_verified"] is False
        assert contract["entitlement_verified"] is False
        seen = set()
        for endpoint in contract["endpoint_catalog"]:
            assert endpoint["method"] in {"GET", "POST", "PUT", "PATCH", "DELETE"}
            assert endpoint["path"].startswith("/")
            assert endpoint["source_url"].startswith(("https://developer.adobe.com/", "https://experienceleague.adobe.com/", "https://developer.frame.io/"))
            assert endpoint["verified_against_official_docs"] is True
            key = (endpoint["method"], endpoint["path"], endpoint.get("api_family"), endpoint.get("deployment_variant"), endpoint.get("base_url"), endpoint.get("base_url_pattern"))
            assert key not in seen, f"duplicate endpoint {family}: {key}"
            seen.add(key)
    assert sum(observed.values()) == 176



def test_discovery_inventory_reconciles_selected_pending_and_end_of_life_surfaces():
    inventory = json.loads((API_ROOT / "official_api_catalog_inventory.json").read_text(encoding="utf-8"))
    scope = inventory["current_repository_scope"]
    pending = inventory["confirmed_additional_api_reference_surfaces"]
    assert scope["selected_api_families"] == 10
    assert scope["recorded_endpoint_entries"] == 176
    assert scope["confirmed_additional_api_reference_surfaces_total"] == 10
    assert scope["confirmed_additional_api_reference_surfaces_not_yet_integrated"] == 9
    assert scope["confirmed_additional_api_reference_surfaces_end_of_life"] == 1
    assert len(pending) == 10
    assert not any(item["name"] == "Adobe Stock API" for item in pending)
    lightroom = next(item for item in pending if item["name"] == "Adobe Lightroom API")
    assert lightroom["lifecycle_status"] == "END_OF_LIFE"
    assert lightroom["status"] == "END_OF_LIFE_2026-07-31_DO_NOT_CREATE_NEW_INTEGRATION"


def test_firefly_status_operations_keep_their_distinct_official_hosts():
    contract = json.loads(
        (API_ROOT / "adobe_firefly_services_api_ecosystem/api_contract.json").read_text(encoding="utf-8")
    )
    background = next(item for item in contract["endpoint_catalog"] if item.get("operation") == "Poll background removal job")
    photoshop = next(item for item in contract["endpoint_catalog"] if item.get("operation") == "Get asynchronous job status")
    assert background["base_url"] == "https://image.adobe.io"
    assert photoshop["base_url"] == "https://photoshop-api.adobe.io"

def test_shared_client_requires_https_base_url():
    with pytest.raises(ValueError, match="HTTPS"):
        AdobeApiClient(base_url="http://api.adobe.com", token_provider=_StaticTokenProvider())


@pytest.mark.parametrize("path", ["https://example.invalid/steal", "../outside", "nested/../../outside"])
def test_shared_client_rejects_unsafe_relative_paths(path):
    client = AdobeApiClient(base_url="https://api.adobe.com/", token_provider=_StaticTokenProvider())
    with pytest.raises(ValueError):
        client.request("GET", path)


def test_oauth_readiness_reports_secret_presence_without_claiming_connection():
    assert oauth_readiness({}).configured is False
    assert oauth_readiness({"ADOBE_CLIENT_ID": "id", "ADOBE_CLIENT_SECRET": "secret"}).configured is False
    assert oauth_readiness({"ADOBE_CLIENT_ID": "id", "ADOBE_CLIENT_SECRET": "secret", "ADOBE_SCOPES": "openid,AdobeID"}).configured is True


def test_retry_policy_rejects_invalid_attempt_count():
    with pytest.raises(ValueError, match="Invalid retry policy"):
        RetryPolicy(max_attempts=0)


def test_pagination_stops_when_provider_returns_no_next_cursor():
    pages = list(iter_pages(lambda cursor: {"cursor": "next" if cursor is None else None}, lambda page: page["cursor"]))
    assert len(pages) == 2


def test_adobe_family_managers_read_their_official_contracts():
    import importlib
    for family in sorted(EXPECTED_FAMILIES):
        module = importlib.import_module(f"backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.{family}.manager")
        manager = module.get_manager()
        metadata = manager.get_metadata()
        assert metadata["provider"] == "adobe"
        assert metadata["official_documentation_url"].startswith("https://developer.adobe.com/")
        assert metadata["live_connection_verified"] is False
        contract = json.loads((API_ROOT / family / "api_contract.json").read_text(encoding="utf-8"))
        assert metadata["endpoint_catalog_count"] == len(contract["endpoint_catalog"])
        assert manager.is_implementable() is False


def test_adobe_provider_manager_reconciles_ten_contracts_and_176_entries():
    from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.manager import get_manager
    status = get_manager().status()
    assert status["family_count"] == 10
    assert status["official_references_recorded"] == 10
    assert status["account_entitlements_verified"] == 0
    assert status["endpoint_catalogs_populated"] == 10
    assert status["endpoint_catalog_entries_total"] == 176
    assert status["endpoint_catalogs_partial"] == 10
    assert status["live_api_connections_verified"] == 0


def test_adobe_oauth_server_to_server_token_provider_caches_and_renews_tokens():
    now = [1000.0]
    calls = []

    def fake_opener(request, timeout):
        calls.append((request, timeout))
        token = f"test-token-{len(calls)}"
        return io.BytesIO(json.dumps({
            "access_token": token,
            "token_type": "bearer",
            "expires_in": 120,
        }).encode())

    provider = AdobeOAuthServerToServerTokenProvider(
        client_id="test-client",
        client_secret="test-secret",
        scopes="openid, AdobeID",
        opener=fake_opener,
        clock=lambda: now[0],
    )
    assert provider.get_access_token() == "test-token-1"
    assert provider.get_access_token() == "test-token-1"
    assert len(calls) == 1
    request, timeout = calls[0]
    assert request.full_url == "https://ims-na1.adobelogin.com/ims/token/v3"
    assert request.get_header("Content-type") == "application/x-www-form-urlencoded"
    body = request.data.decode()
    assert "grant_type=client_credentials" in body
    assert "scope=openid%2CAdobeID" in body
    assert "test-secret" not in request.headers.values()
    assert timeout == 15.0

    now[0] += 61
    assert provider.get_access_token() == "test-token-2"
    assert len(calls) == 2


def test_adobe_oauth_server_to_server_requires_explicit_scopes():
    with pytest.raises(ValueError, match="ADOBE_SCOPES"):
        AdobeOAuthServerToServerTokenProvider(
            client_id="test-client",
            client_secret="test-secret",
            scopes="",
        )


def test_adobe_oauth_server_to_server_rejects_invalid_token_response():
    provider = AdobeOAuthServerToServerTokenProvider(
        client_id="test-client",
        client_secret="test-secret",
        scopes="openid",
        opener=lambda request, timeout: io.BytesIO(b'{"access_token":"x","expires_in":0}'),
    )
    with pytest.raises(AdobeOAuthError, match="invalid token response"):
        provider.get_access_token()
