"""Offline Adobe api checks."""

from __future__ import annotations

if __name__ == "__main__":
    from pathlib import Path
    import subprocess
    import sys

    runner = Path(__file__).resolve().parents[1] / "test_adobe_ecosystem.py"
    raise SystemExit(subprocess.call([sys.executable, str(runner), "api", *sys.argv[1:]]))

import io
import json
import tempfile
import unittest
from pathlib import Path
from urllib.parse import parse_qs

import pytest

from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.adobe_pdf_services_api_ecosystem.auth import (
    PDF_SERVICES_TOKEN_URL,
    AdobePdfServicesTokenProvider,
)
from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.adobe_pdf_services_api_ecosystem.client import (
    PdfServicesClient,
)
from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.adobe_stock_api_ecosystem.client import (
    AdobeStockClient,
)
from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.official_api_reference_catalog import (
    API_NAMES,
    get_catalog,
)
from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.shared.auth import (
    AdobeOAuthError,
    AdobeOAuthServerToServerTokenProvider,
    oauth_readiness,
)
from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.shared.client import (
    AdobeApiClient,
)
from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.shared.pagination import (
    iter_pages,
)
from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.shared.retry import (
    RetryPolicy,
)

API_ROOT = (
    Path(__file__).resolve().parents[6]
    / "backend/api/global_ecosystem/global_api_ecosystem/adobe_api_ecosystem"
)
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
    assert all(
        item["vendor"] == "Adobe"
        and item["live_connection_verified"] is False
        and item["authentication_configured"] is False
        for item in items
    )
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
            assert endpoint["source_url"].startswith(
                (
                    "https://developer.adobe.com/",
                    "https://experienceleague.adobe.com/",
                    "https://developer.frame.io/",
                )
            )
            assert endpoint["verified_against_official_docs"] is True
            key = (
                endpoint["method"],
                endpoint["path"],
                endpoint.get("api_family"),
                endpoint.get("deployment_variant"),
                endpoint.get("base_url"),
                endpoint.get("base_url_pattern"),
            )
            assert key not in seen, f"duplicate endpoint {family}: {key}"
            seen.add(key)
    assert sum(observed.values()) == 176


def test_discovery_inventory_reconciles_selected_pending_and_end_of_life_surfaces():
    inventory = json.loads(
        (API_ROOT / "official_api_catalog_inventory.json").read_text(encoding="utf-8")
    )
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
    background = next(
        item
        for item in contract["endpoint_catalog"]
        if item.get("operation") == "Poll background removal job"
    )
    photoshop = next(
        item
        for item in contract["endpoint_catalog"]
        if item.get("operation") == "Get asynchronous job status"
    )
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
    assert (
        oauth_readiness({"ADOBE_CLIENT_ID": "id", "ADOBE_CLIENT_SECRET": "secret"}).configured is False
    )
    assert (
        oauth_readiness(
            {"ADOBE_CLIENT_ID": "id", "ADOBE_CLIENT_SECRET": "secret", "ADOBE_SCOPES": "openid,AdobeID"}
        ).configured
        is True
    )


def test_retry_policy_rejects_invalid_attempt_count():
    with pytest.raises(ValueError, match="Invalid retry policy"):
        RetryPolicy(max_attempts=0)


def test_pagination_stops_when_provider_returns_no_next_cursor():
    pages = list(
        iter_pages(
            lambda cursor: {"cursor": "next" if cursor is None else None}, lambda page: page["cursor"]
        )
    )
    assert len(pages) == 2


def test_adobe_family_managers_read_their_official_contracts():
    import importlib

    for family in sorted(EXPECTED_FAMILIES):
        module = importlib.import_module(
            f"backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.{family}.manager"
        )
        manager = module.get_manager()
        metadata = manager.get_metadata()
        assert metadata["provider"] == "adobe"
        assert metadata["official_documentation_url"].startswith("https://developer.adobe.com/")
        assert metadata["live_connection_verified"] is False
        contract = json.loads((API_ROOT / family / "api_contract.json").read_text(encoding="utf-8"))
        assert metadata["endpoint_catalog_count"] == len(contract["endpoint_catalog"])
        assert manager.is_implementable() is False


def test_adobe_provider_manager_reconciles_ten_contracts_and_176_entries():
    from backend.api.global_ecosystem.global_api_ecosystem.adobe_api_ecosystem.manager import (
        get_manager,
    )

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
        return io.BytesIO(
            json.dumps(
                {
                    "access_token": token,
                    "token_type": "bearer",
                    "expires_in": 120,
                }
            ).encode()
        )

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


@pytest.mark.parametrize("family", sorted(EXPECTED_FAMILIES))
def test_family_contract_sources_and_readiness(family):
    contract = json.loads((API_ROOT / family / "api_contract.json").read_text(encoding="utf-8"))
    assert contract["provider"] == "adobe"
    assert contract["live_connection_verified"] is False
    assert contract["entitlement_verified"] is False
    catalog = contract["endpoint_catalog"]
    assert isinstance(catalog, list)
    if family not in ("adobe_analytics_api_ecosystem", "adobe_stock_api_ecosystem"):
        assert "endpoint_catalog_status" in contract
        if not catalog:
            assert contract["endpoint_catalog_status"].startswith("BLOCKED_")
    allowed = ("https://developer.adobe.com/",)
    if family in ("adobe_commerce_api_ecosystem", "adobe_experience_platform_api_ecosystem"):
        allowed += ("https://experienceleague.adobe.com/",)
    if family == "adobe_video_frameio_api_ecosystem":
        allowed += ("https://developer.frame.io/",)
    for endpoint in catalog:
        assert endpoint["source_url"].startswith(allowed)
        assert endpoint["verified_against_official_docs"] is True


class AdobeAnalyticsContractTests(unittest.TestCase):
    def setUp(self):
        self.contract = json.loads(
            (API_ROOT / "adobe_analytics_api_ecosystem" / "api_contract.json").read_text(
                encoding="utf-8"
            )
        )

    def test_family_version_and_readiness(self):
        self.assertEqual(self.contract["provider"], "adobe")
        self.assertEqual(self.contract["family_id"], "analytics")
        self.assertEqual(self.contract["api_version"], "2.0")
        self.assertFalse(self.contract["live_connection_verified"])
        self.assertFalse(self.contract["entitlement_verified"])

    def test_endpoint_records_are_official_and_counted(self):
        endpoints = self.contract["endpoint_catalog"]
        self.assertEqual(len(endpoints), self.contract["endpoint_catalog_count"])
        for item in endpoints:
            self.assertIn(item["method"], {"GET", "POST", "PUT", "PATCH", "DELETE"})
            self.assertTrue(item["path"].startswith("/"))
            self.assertTrue(item["source_url"].startswith("https://developer.adobe.com/analytics-apis/"))
            self.assertIs(item["verified_against_official_docs"], True)

    def test_no_retired_14_or_wsse_routes(self):
        self.assertTrue(all("/1.4/" not in item["path"] for item in self.contract["endpoint_catalog"]))
        self.assertNotIn("WSSE", self.contract["authentication"])


class AdobeStockContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = json.loads(
            (API_ROOT / "adobe_stock_api_ecosystem" / "api_contract.json").read_text(encoding="utf-8")
        )

    def test_family_identity_and_readiness_are_truthful(self):
        self.assertEqual(self.contract["provider"], "adobe")
        self.assertEqual(self.contract["family_id"], "stock")
        self.assertFalse(self.contract["live_connection_verified"])
        self.assertFalse(self.contract["entitlement_verified"])

    def test_catalog_count_and_method_path_records(self):
        catalog = self.contract["endpoint_catalog"]
        self.assertEqual(len(catalog), 14)
        self.assertEqual(self.contract["endpoint_catalog_count"], 14)
        self.assertEqual(len({item["operation"] for item in catalog}), 14)
        self.assertEqual(
            {m: sum(item["method"] == m for item in catalog) for m in ("GET", "POST", "DELETE")},
            {"GET": 10, "POST": 3, "DELETE": 1},
        )
        self.assertEqual(len({(item["base_url"], item["path"]) for item in catalog}), 10)

    def test_every_operation_is_source_attributed(self):
        for item in self.contract["endpoint_catalog"]:
            self.assertIn(item["method"], {"GET", "POST", "DELETE"})
            self.assertTrue(item["path"].startswith("/"))
            self.assertTrue(item["source_url"].startswith("https://developer.adobe.com/"))
            self.assertIs(item["verified_against_official_docs"], True)

    def test_sensitive_operations_are_not_auto_retried(self):
        by_name = {item["operation"]: item for item in self.contract["endpoint_catalog"]}
        for name in (
            "content_license_get",
            "content_license_post",
            "enterprise_report_csv_create_post",
            "enterprise_report_csv_delete",
            "licensed_asset_download_get",
        ):
            self.assertFalse(by_name[name]["automatic_retry_allowed"])

    def test_authentication_boundary_is_explicit(self):
        access = self.contract["access_restrictions"]
        self.assertIn("x-api-key", access["required_headers"])
        self.assertIn("x-Product", access["required_headers"])
        self.assertIn("content_license_get", access["bearer_token_required_for"])
        self.assertIn("search_files_get", access["bearer_token_optional_for"])


class FakeToken:
    def get_access_token(self):
        return "test-token"


class FakeResponse:
    status = 200
    headers = {"Content-Type": "application/json"}

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return b'{"ok":true}'


class AdobeStockClientTests(unittest.TestCase):
    def setUp(self):
        self.calls = []
        self.client = AdobeStockClient(api_key="key", product="test-product", opener=self.fake_open)

    def fake_open(self, request, timeout=20):
        self.calls.append((request, timeout))
        return FakeResponse()

    def test_search_requires_identification_headers_without_bearer_by_default(self):
        result = self.client.request_operation(
            "search_files_get", params={"search_parameters[ words ]": "tree"}
        )
        request = self.calls[-1][0]
        self.assertEqual(result["body"], {"ok": True})
        self.assertEqual(request.get_header("X-api-key"), "key")
        self.assertEqual(request.get_header("X-product"), "test-product")
        self.assertIsNone(request.get_header("Authorization"))

    def test_search_can_opt_into_bearer(self):
        self.client.token_provider = FakeToken()
        self.client.request_operation("search_files_get", include_optional_bearer=True)
        self.assertEqual(self.calls[-1][0].get_header("Authorization"), "Bearer test-token")

    def test_license_operation_requires_bearer_and_never_retries(self):
        with self.assertRaisesRegex(ValueError, "bearer-token provider"):
            self.client.request_operation("content_license_get", params={"content_id": "123"})
        self.client.token_provider = FakeToken()
        self.client.request_operation("content_license_get", params={"content_id": "123"})
        self.assertEqual(len(self.calls), 1)
        self.assertEqual(self.calls[-1][0].get_header("Authorization"), "Bearer test-token")

    def test_download_uses_exact_stock_url_token_query_and_no_auth_header(self):
        self.client.token_provider = FakeToken()
        url = "https://stock.adobe.com/Rest/Libraries/Download/123/1"
        self.client.request_operation("licensed_asset_download_get", download_url=url)
        request = self.calls[-1][0]
        self.assertIn("token=test-token", request.full_url)
        self.assertIsNone(request.get_header("Authorization"))
        self.assertIsNone(request.get_header("X-api-key"))

    def test_download_rejects_untrusted_host(self):
        self.client.token_provider = FakeToken()
        with self.assertRaisesRegex(ValueError, "exact HTTPS stock.adobe.com"):
            self.client.request_operation(
                "licensed_asset_download_get",
                download_url="https://evil.example/Rest/Libraries/Download/1/1",
            )

    def test_path_parameters_are_encoded(self):
        self.client.token_provider = FakeToken()
        self.client.request_operation(
            "enterprise_report_csv_details_get", path_params={"enterprise_report_id": "a/b c"}
        )
        self.assertIn("a%2Fb%20c", self.calls[-1][0].full_url)

    def test_post_body_requires_explicit_operation(self):
        with self.assertRaisesRegex(ValueError, "not both"):
            self.client.request_operation("content_license_post", json_body={"x": 1}, body=b"x")

    def test_catalog_count_and_unique_ids(self):
        contract = self.client._contract()
        self.assertEqual(contract["endpoint_catalog_count"], len(contract["endpoint_catalog"]))
        ids = [item["operation"] for item in contract["endpoint_catalog"]]
        self.assertEqual(len(ids), len(set(ids)))


class _Response:
    def __init__(self, payload):
        self.payload = json.dumps(payload).encode("utf-8")
        self.headers = {"Content-Type": "application/json"}

    def __enter__(self):
        return self

    def __exit__(self, *args):
        return False

    def read(self):
        return self.payload


class _Provider:
    def get_access_token(self):
        return "mock-pdf-token"


class _Opener:
    def __init__(self):
        self.calls = []

    def __call__(self, request, timeout):
        self.calls.append((request, timeout))
        return _Response({"access_token": "pdf-token", "token_type": "bearer", "expires_in": 3600})


class _ApiOpener:
    def __init__(self):
        self.request = None

    def open(self, request, timeout):
        self.request = request
        return _Response({"ok": True})


class PdfServicesAuthTests(unittest.TestCase):
    def test_uses_pdf_services_token_endpoint_and_form_fields_without_ims_scope(self):
        opener = _Opener()
        provider = AdobePdfServicesTokenProvider(
            client_id="client-id",
            client_secret="client-secret",
            opener=opener,
            clock=lambda: 100.0,
            expiry_skew_seconds=0,
        )
        self.assertEqual(provider.get_access_token(), "pdf-token")
        request, timeout = opener.calls[0]
        self.assertEqual(request.full_url, PDF_SERVICES_TOKEN_URL)
        fields = parse_qs(request.data.decode("ascii"))
        self.assertEqual(fields["client_id"], ["client-id"])
        self.assertEqual(fields["client_secret"], ["client-secret"])
        self.assertNotIn("scope", fields)
        self.assertEqual(timeout, 15.0)

    def test_caches_token_until_expiry(self):
        opener = _Opener()
        now = [100.0]
        provider = AdobePdfServicesTokenProvider(
            client_id="client-id",
            client_secret="client-secret",
            opener=opener,
            clock=lambda: now[0],
            expiry_skew_seconds=0,
        )
        self.assertEqual(provider.get_access_token(), "pdf-token")
        self.assertEqual(provider.get_access_token(), "pdf-token")
        self.assertEqual(len(opener.calls), 1)

    def test_client_adds_required_x_api_key(self):
        client = PdfServicesClient(
            base_url="https://pdf-services.adobe.io",
            token_provider=_Provider(),
            client_id="client-id",
        )
        opener = _ApiOpener()
        client._opener = opener
        self.assertEqual(client.request("GET", "assets"), {"ok": True})
        self.assertEqual(opener.request.get_header("X-api-key"), "client-id")
        self.assertEqual(opener.request.get_header("Authorization"), "Bearer mock-pdf-token")

    def test_client_rejects_conflicting_api_key(self):
        client = PdfServicesClient(
            base_url="https://pdf-services.adobe.io",
            token_provider=_Provider(),
            client_id="client-id",
        )
        with self.assertRaises(ValueError):
            client.request("GET", "assets", headers={"x-api-key": "other-client"})


class ContractOperationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.contract = Path(self.temp.name) / "api_contract.json"
        self.contract.write_text(
            json.dumps(
                {
                    "endpoint_catalog": [
                        {
                            "operation": "Get agreement",
                            "method": "GET",
                            "path": "/api/v6/agreements/{agreementId}",
                        },
                        {
                            "operation": "Create agreement",
                            "method": "POST",
                            "path": "/api/v6/agreements",
                        },
                    ]
                }
            ),
            encoding="utf-8",
        )
        self.client = AdobeApiClient.__new__(AdobeApiClient)
        self.calls = []
        self.client.request = lambda *args, **kwargs: self.calls.append((args, kwargs)) or {"ok": True}

    def tearDown(self):
        self.temp.cleanup()

    def test_resolves_catalog_path_and_encodes_path_parameter(self):
        result = self.client.request_catalog_operation(
            str(self.contract), "Get agreement", path_params={"agreementId": "a/b c"}
        )
        self.assertEqual(result, {"ok": True})
        self.assertEqual(self.calls[0][0], ("GET", "api/v6/agreements/a%2Fb%20c"))

    def test_rejects_missing_path_parameter(self):
        with self.assertRaisesRegex(ValueError, "Path parameter mismatch"):
            self.client.request_catalog_operation(str(self.contract), "Get agreement")

    def test_rejects_json_body_for_get(self):
        with self.assertRaisesRegex(ValueError, "do not accept a JSON body"):
            self.client.request_catalog_operation(
                str(self.contract),
                "Get agreement",
                path_params={"agreementId": "123"},
                json_body={"unexpected": True},
            )

    def test_dispatches_post_body(self):
        self.client.request_catalog_operation(
            str(self.contract), "Create agreement", json_body={"name": "test"}
        )
        self.assertEqual(self.calls[0][0], ("POST", "api/v6/agreements"))
        self.assertEqual(self.calls[0][1]["json_body"], {"name": "test"})
