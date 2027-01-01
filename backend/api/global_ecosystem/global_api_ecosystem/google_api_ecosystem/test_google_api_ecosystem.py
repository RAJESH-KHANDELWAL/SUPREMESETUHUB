"""Structural and behavior tests for Google's API ecosystem registry."""
from __future__ import annotations

from pathlib import Path

import pytest

from backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem.product_catalog import GOOGLE_API_PRODUCTS

from backend.api.global_ecosystem.global_api_ecosystem.google_api_ecosystem import (
    GOOGLE_API_ECOSYSTEM,
    get_manager,
)




def test_google_api_hierarchy_has_provider_work_and_api_ecosystem():
    hierarchy = get_manager().hierarchy()
    assert hierarchy["provider"] == "Google"
    assert hierarchy["provider_api_work"].startswith("Google APIs")
    assert hierarchy["api_ecosystem"] == "GOOGLE API ECOSYSTEM"
    assert hierarchy["api_path"].endswith("/google_api_ecosystem")
    assert len(hierarchy["service_groups"]) == 5


def test_every_registered_api_has_one_existing_package_directory():
    children = GOOGLE_API_ECOSYSTEM["children"]
    ids = [item["id"] for item in children]
    folders = [item["folder"] for item in children]

    assert len(children) == 23
    assert len(ids) == len(set(ids))
    assert len(folders) == len(set(folders))

    api_root = Path(__file__).resolve().parent
    for folder in folders:
        package = api_root / folder
        assert package.is_dir(), f"Missing registered API package: {folder}"
        assert (package / "service.py").is_file(), f"Missing API service implementation: {folder}"


def test_api_groups_cover_every_registered_api_exactly_once():
    groups = GOOGLE_API_ECOSYSTEM["api_service_groups"]
    grouped_ids = [api_id for api_ids in groups.values() for api_id in api_ids]
    registered_ids = [item["id"] for item in GOOGLE_API_ECOSYSTEM["children"]]

    assert len(grouped_ids) == len(set(grouped_ids))
    assert set(grouped_ids) == set(registered_ids)


def test_api_manager_does_not_claim_live_connectivity():
    manager = get_manager()
    status = manager.status()
    assert status["api_count"] == 129
    assert status["product_count"] == 129
    assert status["api_family_count"] == 23
    assert manager.list_products()["count"] == 129
    assert status["live_connection_verified"] is False
    assert manager.get_api("gmail")["folder"] == "google_gmail_api_ecosystem"
    assert manager.get_api("unknown-google-api") is None



def test_every_registered_api_exports_a_product_adapter():
    import importlib

    package_root = (
        "backend.api.global_ecosystem.global_api_ecosystem."
        "google_api_ecosystem"
    )
    for item in GOOGLE_API_ECOSYSTEM["children"]:
        module = importlib.import_module(
            f"{package_root}.{item['folder']}.service"
        )
        adapter = getattr(module, "APIService")
        assert adapter.API_ROOT.startswith("https://"), item["id"]
        assert callable(adapter), item["id"]


def test_api_catalog_uses_the_canonical_root_path():
    groups = get_manager().list_groups()
    expected = (
        "backend/api/global_ecosystem/global_api_ecosystem/"
        "google_api_ecosystem"
    )
    assert groups["api_path"] == expected


def test_shared_transport_rejects_absolute_and_traversal_paths():
    import pytest
    from .transport import GoogleRESTAPIService

    adapter = GoogleRESTAPIService()
    adapter.API_ROOT = "https://example.googleapis.com/v1"
    with pytest.raises(ValueError, match="API_PATH_MUST_BE_RELATIVE"):
        adapter.build_url("../other")
    with pytest.raises(ValueError, match="API_PATH_MUST_BE_RELATIVE"):
        adapter.build_url("https://attacker.example/path")



def test_canonical_api_product_catalog_matches_core_and_existing_packages():
    import json

    api_root = Path(__file__).resolve().parent
    repository_root = api_root.parents[4]
    core_index_path = (
        repository_root
        / "backend/core/global_ecosystem/global_core_ecosystem/"
        "google_core_ecosystem/product_ecosystem_index.json"
    )
    assert core_index_path.is_file(), "Canonical Google Core product index is missing"
    core_index = json.loads(core_index_path.read_text(encoding="utf-8"))
    core_ids = {item["product_id"] for item in core_index["product_ecosystems"]}

    product_ids = [item["product_id"] for item in GOOGLE_API_PRODUCTS]
    api_folders = [item["api_folder"] for item in GOOGLE_API_PRODUCTS]

    assert len(GOOGLE_API_PRODUCTS) == 129
    assert len(product_ids) == len(set(product_ids)) == 129
    assert len(api_folders) == len(set(api_folders)) == 129
    assert set(product_ids) == core_ids

    identities = {row["product_id"]: row for row in core_index["product_ecosystems"]}
    assert len(identities) == len(core_index["product_ecosystems"]) == core_index["source_offering_count"]
    for row in GOOGLE_API_PRODUCTS:
        identity = identities[row["product_id"]]
        assert row["product_name"] == identity["product_name"]
        assert row["category"] == identity["category"]
        assert row["core_folder"] == Path(identity["core_path"]).name
        assert row["legacy_api_name"] == identity["api"]

    for folder in api_folders:
        package = api_root / folder
        assert package.is_dir(), f"Missing canonical API package: {folder}"
        assert (package / "manager.py").is_file(), f"Missing Python manager: {folder}"
        assert (package / "manager.php").is_file(), f"Missing PHP manager: {folder}"


def test_api_catalog_never_claims_unverified_live_connectivity():
    for product in GOOGLE_API_PRODUCTS:
        assert product["live_connection_verified"] is False
        assert product["api_status"] in {
            "NOT_VERIFIED",
            "NO_OFFICIAL_API_RECORDED",
        }


def test_official_api_assessment_imports_and_reports_pending_without_payload():
    from .official_api_assessment_catalog import get_api_assessment

    result = get_api_assessment()
    assert result["provider"] == "Google"
    assert result["api_status"] == "NOT_ASSESSED"
    assert result["products"] == []
    assert result["count"] == 0
    assert result["network_fetch_performed"] is False
    assert result["live_connection_verified"] is False


def test_official_api_assessment_uses_supplied_discovery_payload():
    from .official_api_assessment_catalog import get_api_assessment

    result = get_api_assessment({
        "items": [{
            "id": "drive:v3",
            "name": "drive",
            "version": "v3",
            "title": "Drive API",
            "discoveryRestUrl": "https://www.googleapis.com/discovery/rest?version=v3",
            "documentationLink": "https://developers.google.com/drive/api",
            "preferred": True,
        }]
    })
    assert result["api_status"] == "OFFICIAL_DIRECTORY_PAYLOAD_PROVIDED"
    assert result["count"] == 1
    assert result["products"][0]["api_id"] == "drive:v3"
    assert result["products"][0]["verification_status"] == "OFFICIAL_DIRECTORY_ENTRY"
    assert result["live_connection_verified"] is False


def test_official_api_assessment_rejects_invalid_discovery_payload():
    import pytest
    from .official_api_assessment_catalog import get_api_assessment

    with pytest.raises(TypeError, match="DISCOVERY_DOCUMENT_MUST_BE_AN_OBJECT"):
        get_api_assessment([])


def test_shared_transport_injects_credentials_and_returns_structured_response():
    from .transport import GoogleRESTAPIService

    captured = {}
    def fake_transport(method, url, headers, body, timeout):
        captured.update(method=method, url=url, headers=headers, body=body, timeout=timeout)
        return {"status_code": 200, "headers": {"Content-Type": "application/json"}, "body": {"ok": True}}

    service = GoogleRESTAPIService(transport=fake_transport, timeout_seconds=7)
    service.API_ROOT = "https://drive.googleapis.com/drive/v3"
    result = service.request_response(
        "GET", "files", access_token="test-token", query={"pageSize": 10}
    )
    assert result["status_code"] == 200
    assert result["body"] == {"ok": True}
    assert captured["url"] == "https://drive.googleapis.com/drive/v3/files?pageSize=10"
    assert captured["headers"]["Authorization"] == "Bearer test-token"
    assert captured["timeout"] == 7


def test_shared_transport_rejects_header_injection_and_reserved_headers():
    import pytest
    from .transport import GoogleRESTAPIService

    service = GoogleRESTAPIService(transport=lambda *args: {})
    service.API_ROOT = "https://drive.googleapis.com/drive/v3"
    with pytest.raises(ValueError, match="INVALID_OR_RESERVED_HTTP_HEADER"):
        service.request("GET", "files", access_token="token", headers={"X-Test": "ok\nInjected: yes"})
    with pytest.raises(ValueError, match="INVALID_OR_RESERVED_HTTP_HEADER"):
        service.request("GET", "files", access_token="token", headers={"Authorization": "Bearer attacker"})


def test_shared_transport_maps_http_errors_to_sanitized_exception():
    import pytest
    from .transport import GoogleAPIRequestError, GoogleRESTAPIService

    service = GoogleRESTAPIService(
        transport=lambda *args: {"status_code": 403, "headers": {}, "body": {"private": "provider detail"}}
    )
    service.API_ROOT = "https://drive.googleapis.com/drive/v3"
    with pytest.raises(GoogleAPIRequestError, match="GOOGLE_API_HTTP_ERROR:403") as caught:
        service.request("GET", "files", access_token="token")
    assert caught.value.status_code == 403
    assert "provider detail" not in str(caught.value)


def test_compatibility_client_delegates_to_shared_transport():
    from .client import GoogleAPIClient

    captured = {}
    def fake_transport(method, url, headers, body, timeout):
        captured.update(method=method, url=url, headers=headers, body=body, timeout=timeout)
        return {"status_code": 200, "headers": {}, "body": {"delegated": True}}

    client = GoogleAPIClient(lambda: "client-token", transport=fake_transport)
    result = client.request(
        "GET",
        "https://www.googleapis.com/drive/v3/files?corpora=user",
        params={"pageSize": 5},
    )
    assert result["body"] == {"delegated": True}
    assert captured["url"] == "https://www.googleapis.com/drive/v3/files?corpora=user&pageSize=5"
    assert captured["headers"]["Authorization"] == "Bearer client-token"


def test_compatibility_client_rejects_non_google_hosts_and_nonstandard_ports():
    import pytest
    from .client import GoogleAPIClient

    client = GoogleAPIClient(lambda: "token", transport=lambda *args: {})
    with pytest.raises(ValueError, match="GOOGLE_API_URL_MUST_USE_HTTPS_GOOGLEAPIS_COM_HOST"):
        client.request("GET", "https://googleapis.com.attacker.example/v1/test")
    with pytest.raises(ValueError, match="GOOGLE_API_URL_MUST_USE_HTTPS_GOOGLEAPIS_COM_HOST"):
        client.request("GET", "https://www.googleapis.com:8443/v1/test")


def test_shared_transport_rejects_malformed_bearer_tokens():
    import pytest
    from .transport import GoogleRESTAPIService

    service = GoogleRESTAPIService(transport=lambda *args: {})
    service.API_ROOT = "https://drive.googleapis.com/drive/v3"
    with pytest.raises(ValueError, match="GOOGLE_OAUTH_ACCESS_TOKEN_REQUIRED"):
        service.request("GET", "files", access_token="token\nInjected: yes")


def test_shared_transport_rejects_non_google_api_hosts_and_ports():
    import pytest
    from .transport import GoogleRESTAPIService

    service = GoogleRESTAPIService(transport=lambda *args: {})
    service.API_ROOT = "https://attacker.example/v1"
    with pytest.raises(ValueError, match="GOOGLE_API_ROOT_MUST_USE_HTTPS_GOOGLEAPIS_COM_HOST"):
        service.build_url("items")
    service.API_ROOT = "https://drive.googleapis.com:8443/drive/v3"
    with pytest.raises(ValueError, match="GOOGLE_API_ROOT_MUST_USE_HTTPS_GOOGLEAPIS_COM_HOST"):
        service.build_url("files")

def test_bearer_token_provider_rejects_control_characters_and_bad_providers():
    import pytest
    from .authentication.token_provider import bearer_headers

    assert bearer_headers(lambda: "valid-token") == {
        "Authorization": "Bearer valid-token",
        "Accept": "application/json",
    }
    for token in ("", " token", "token ", "token\\nInjected: yes", "token\\x7f"):
        with pytest.raises(ValueError, match="GOOGLE_ACCESS_TOKEN_REQUIRED"):
            bearer_headers(lambda value=token: value)
    with pytest.raises(TypeError, match="GOOGLE_ACCESS_TOKEN_PROVIDER_MUST_BE_CALLABLE"):
        bearer_headers(None)

def test_gmail_credentials_are_persisted_atomically_with_restricted_permissions(tmp_path):
    import json
    import os
    import stat
    from types import SimpleNamespace
    from .google_gmail_api_ecosystem.service import GmailAPIService

    service = GmailAPIService(token_path=str(tmp_path / "private" / "token.json"))
    credentials = SimpleNamespace(to_json=lambda: json.dumps({"refresh_token": "test-secret"}))
    service._persist_credentials(credentials)

    assert json.loads(service.token_path.read_text(encoding="utf-8")) == {
        "refresh_token": "test-secret"
    }
    assert stat.S_IMODE(os.stat(service.token_path).st_mode) == 0o600
    assert list(service.token_path.parent.glob("*.tmp")) == []


def test_gmail_status_does_not_misrepresent_token_file_as_verified_connection(tmp_path):
    from .google_gmail_api_ecosystem.service import GmailAPIService

    token_path = tmp_path / "token.json"
    token_path.write_text("{}", encoding="utf-8")
    service = GmailAPIService(token_path=str(token_path))
    status = service.status()

    assert status["authorization_record_present"] is True
    assert status["connected"] is False
    assert status["connection_verified"] is False

def test_registered_rest_api_families_share_the_canonical_transport():
    import importlib

    package_root = (
        "backend.api.global_ecosystem.global_api_ecosystem."
        "google_api_ecosystem"
    )
    # Import the base class through the same canonical package namespace used
    # to load adapters below. Mixing the legacy top-level namespace with the
    # backend-qualified namespace creates two distinct Python class objects.
    GoogleRESTAPIService = importlib.import_module(
        f"{package_root}.transport"
    ).GoogleRESTAPIService
    sdk_adapters = {"gmail", "gemini"}
    for item in GOOGLE_API_ECOSYSTEM["children"]:
        if item["id"] in sdk_adapters:
            continue
        module = importlib.import_module(f"{package_root}.{item['folder']}.service")
        adapter = module.APIService
        assert issubclass(adapter, GoogleRESTAPIService), item["id"]
        instance = adapter(transport=lambda *args: {
            "status_code": 200, "headers": {}, "body": {}
        })
        assert instance.build_url("health").startswith(adapter.API_ROOT.rstrip("/") + "/")
        assert instance.status()["live_connection_verified"] is False

def test_gmail_oauth_rejects_mismatched_state_before_token_exchange():
    import pytest
    from .google_gmail_api_ecosystem.service import GmailAPIService, GmailConfigurationError

    service = GmailAPIService()
    with pytest.raises(GmailConfigurationError, match="OAuth state validation failed"):
        service.complete_authorization("authorization-code", "attacker-state", "session-state")



def test_shared_transport_rejects_oversized_or_non_json_request_bodies():
    import pytest
    from .transport import GoogleRESTAPIService, MAX_REQUEST_BODY_BYTES

    service = GoogleRESTAPIService(transport=lambda *args: {
        "status_code": 200, "headers": {}, "body": {}
    })
    service.API_ROOT = "https://drive.googleapis.com/drive/v3"
    with pytest.raises(ValueError, match="GOOGLE_API_REQUEST_BODY_TOO_LARGE"):
        service.request(
            "POST", "files", access_token="token",
            body={"data": "x" * MAX_REQUEST_BODY_BYTES},
        )
    with pytest.raises(ValueError, match="GOOGLE_API_REQUEST_BODY_MUST_BE_JSON_SERIALIZABLE"):
        service.request("POST", "files", access_token="token", body={"bad": object()})


def test_urllib_transport_bounds_success_response_body(monkeypatch):
    import pytest
    from types import SimpleNamespace
    from . import transport

    class OversizedResponse:
        status = 200
        headers = {}
        def __enter__(self):
            return self
        def __exit__(self, *args):
            return False
        def read(self, limit):
            assert limit == transport.MAX_RESPONSE_BODY_BYTES + 1
            return b"x" * limit

    monkeypatch.setattr(transport, "urlopen", lambda *args, **kwargs: OversizedResponse())
    with pytest.raises(transport.GoogleAPIRequestError, match="GOOGLE_API_RESPONSE_TOO_LARGE"):
        transport._urllib_transport("GET", "https://www.googleapis.com/test", {}, None, 1)



def test_shared_transport_rejects_non_object_query_and_header_inputs():
    import pytest
    from .transport import GoogleRESTAPIService

    service = GoogleRESTAPIService(transport=lambda *args: {
        "status_code": 200, "headers": {}, "body": {}
    })
    service.API_ROOT = "https://drive.googleapis.com/drive/v3"

    with pytest.raises(ValueError, match="GOOGLE_API_QUERY_PARAMETERS_MUST_BE_AN_OBJECT"):
        service.build_url("files", query=[("pageSize", "10")])
    with pytest.raises(ValueError, match="GOOGLE_API_QUERY_PARAMETERS_MUST_BE_AN_OBJECT"):
        service.request("GET", "files", access_token="token", query="pageSize=10")
    with pytest.raises(ValueError, match="GOOGLE_API_HEADERS_MUST_BE_AN_OBJECT"):
        service.request("GET", "files", access_token="token", headers=[("X-Test", "value")])



def test_shared_transport_rejects_encoded_path_traversal_and_query_injection():
    import pytest
    from .transport import GoogleRESTAPIService

    service = GoogleRESTAPIService(transport=lambda *args: {
        "status_code": 200, "headers": {}, "body": {}
    })
    service.API_ROOT = "https://drive.googleapis.com/drive/v3"

    for path in (
        "%2e%2e/files",
        "files/%2E%2E/other",
        "files%2f..%2fother",
        "files?alt=media",
        "files%23fragment",
        "files%5c..%5cother",
    ):
        with pytest.raises(ValueError, match="API_PATH_MUST_BE_RELATIVE"):
            service.build_url(path)


def test_google_oauth_authorization_code_exchange_uses_form_encoded_token_contract():
    from urllib.parse import parse_qs
    from .google_identity_oauth_api_ecosystem.service import GoogleIdentityOAuthAPIService

    captured = {}

    def fake_transport(method, url, headers, body, timeout):
        captured.update(method=method, url=url, headers=headers, body=body, timeout=timeout)
        return {
            "status_code": 200,
            "headers": {"Content-Type": "application/json"},
            "body": {"access_token": "test-access-token", "expires_in": 3600},
        }

    service = GoogleIdentityOAuthAPIService(transport=fake_transport)
    result = service.exchange_authorization_code(
        code="authorization-code",
        client_id="client-id",
        client_secret="client-secret",
        redirect_uri="https://example.com/oauth/callback",
    )

    assert result["body"]["access_token"] == "test-access-token"
    assert captured["method"] == "POST"
    assert captured["url"] == "https://oauth2.googleapis.com/token"
    assert captured["headers"]["Content-Type"] == "application/x-www-form-urlencoded"
    assert "Authorization" not in captured["headers"]
    assert parse_qs(captured["body"].decode("utf-8")) == {
        "code": ["authorization-code"],
        "client_id": ["client-id"],
        "client_secret": ["client-secret"],
        "redirect_uri": ["https://example.com/oauth/callback"],
        "grant_type": ["authorization_code"],
    }


def test_google_oauth_authorization_code_exchange_validates_inputs_and_sanitizes_errors():
    import pytest
    from .transport import GoogleAPIRequestError
    from .google_identity_oauth_api_ecosystem.service import GoogleIdentityOAuthAPIService

    service = GoogleIdentityOAuthAPIService(
        transport=lambda *args: {
            "status_code": 400,
            "headers": {},
            "body": {"error": "invalid_grant", "private": "sensitive provider detail"},
        }
    )
    with pytest.raises(ValueError, match="GOOGLE_OAUTH_CODE_REQUIRED_OR_INVALID"):
        service.exchange_authorization_code(
            code="",
            client_id="client-id",
            redirect_uri="https://example.com/callback",
        )
    with pytest.raises(GoogleAPIRequestError, match="GOOGLE_OAUTH_TOKEN_ENDPOINT_HTTP_ERROR:400") as caught:
        service.exchange_authorization_code(
            code="authorization-code",
            client_id="client-id",
            redirect_uri="https://example.com/callback",
        )
    assert "sensitive provider detail" not in str(caught.value)


def test_google_oauth_authorization_code_exchange_rejects_invalid_token_payload():
    import pytest
    from .transport import GoogleAPIRequestError
    from .google_identity_oauth_api_ecosystem.service import GoogleIdentityOAuthAPIService

    service = GoogleIdentityOAuthAPIService(
        transport=lambda *args: {"status_code": 200, "headers": {}, "body": {"expires_in": 3600}}
    )
    with pytest.raises(GoogleAPIRequestError, match="GOOGLE_OAUTH_INVALID_TOKEN_RESPONSE"):
        service.exchange_authorization_code(
            code="authorization-code",
            client_id="client-id",
            redirect_uri="https://example.com/callback",
        )


def test_google_maps_api_key_request_uses_dedicated_query_parameter_without_bearer_header():
    from urllib.parse import parse_qs, urlsplit
    from .google_maps_platform_api_ecosystem.service import GoogleMapsPlatformAPIService

    captured = {}

    def fake_transport(method, url, headers, body, timeout):
        captured.update(method=method, url=url, headers=headers, body=body, timeout=timeout)
        return {
            "status_code": 200,
            "headers": {"Content-Type": "application/json"},
            "body": {"status": "OK", "results": []},
        }

    service = GoogleMapsPlatformAPIService(transport=fake_transport)
    result = service.request_response_with_api_key(
        "GET",
        "geocode/json",
        api_key="restricted-test-key",
        query={"address": "Jaipur"},
    )

    assert result["body"]["status"] == "OK"
    assert captured["method"] == "GET"
    assert urlsplit(captured["url"]).scheme == "https"
    assert urlsplit(captured["url"]).netloc == "maps.googleapis.com"
    assert urlsplit(captured["url"]).path == "/maps/api/geocode/json"
    assert parse_qs(urlsplit(captured["url"]).query) == {
        "address": ["Jaipur"],
        "key": ["restricted-test-key"],
    }
    assert "Authorization" not in captured["headers"]
    assert captured["body"] is None


def test_google_maps_api_key_request_validates_key_and_rejects_duplicate_key_parameter():
    import pytest
    from .google_maps_platform_api_ecosystem.service import GoogleMapsPlatformAPIService

    service = GoogleMapsPlatformAPIService(transport=lambda *args: {
        "status_code": 200, "headers": {}, "body": {}
    })
    with pytest.raises(ValueError, match="GOOGLE_MAPS_API_KEY_REQUIRED_OR_INVALID"):
        service.request_with_api_key("GET", "geocode/json", api_key=" ")
    with pytest.raises(ValueError, match="GOOGLE_MAPS_API_KEY_MUST_USE_DEDICATED_ARGUMENT"):
        service.request_with_api_key(
            "GET",
            "geocode/json",
            api_key="restricted-test-key",
            query={"key": "attacker-controlled-key"},
        )


def test_google_maps_api_key_request_sanitizes_http_errors():
    import pytest
    from .transport import GoogleAPIRequestError
    from .google_maps_platform_api_ecosystem.service import GoogleMapsPlatformAPIService

    service = GoogleMapsPlatformAPIService(
        transport=lambda *args: {
            "status_code": 403,
            "headers": {},
            "body": {"error_message": "private provider detail"},
        }
    )
    with pytest.raises(GoogleAPIRequestError, match="GOOGLE_MAPS_API_HTTP_ERROR:403") as caught:
        service.request_with_api_key(
            "GET", "geocode/json", api_key="restricted-test-key"
        )
    assert "private provider detail" not in str(caught.value)


def test_google_ads_customer_request_uses_v26_oauth_and_optional_manager_header():
    from urllib.parse import urlsplit
    from .google_ads_api_ecosystem.service import GoogleAdsAPIService

    captured = {}

    def fake_transport(method, url, headers, body, timeout):
        captured.update(method=method, url=url, headers=headers, body=body)
        return {"status_code": 200, "headers": {}, "body": {"results": []}}

    service = GoogleAdsAPIService(transport=fake_transport)
    result = service.request_for_customer(
        "POST",
        "123-456-7890",
        "googleAds:search",
        access_token="oauth-access-token",
        login_customer_id="987-654-3210",
        body={"query": "SELECT customer.id FROM customer"},
    )

    assert result == {"results": []}
    assert urlsplit(captured["url"]).netloc == "googleads.googleapis.com"
    assert urlsplit(captured["url"]).path == (
        "/v26/customers/1234567890/googleAds:search"
    )
    assert captured["headers"]["Authorization"] == "Bearer oauth-access-token"
    assert captured["headers"]["login-customer-id"] == "9876543210"
    assert "developer-token" not in {
        name.casefold() for name in captured["headers"]
    }


def test_google_ads_customer_request_omits_manager_header_for_direct_access():
    from .google_ads_api_ecosystem.service import GoogleAdsAPIService

    captured = {}

    def fake_transport(method, url, headers, body, timeout):
        captured.update(url=url, headers=headers)
        return {"status_code": 200, "headers": {}, "body": {"ok": True}}

    service = GoogleAdsAPIService(transport=fake_transport)
    service.request_for_customer(
        "GET",
        "1234567890",
        "campaigns",
        access_token="oauth-access-token",
    )

    assert captured["url"].endswith("/v26/customers/1234567890/campaigns")
    assert "login-customer-id" not in captured["headers"]


def test_google_ads_customer_request_validates_account_context():
    import pytest
    from .google_ads_api_ecosystem.service import GoogleAdsAPIService

    service = GoogleAdsAPIService(transport=lambda *args: {
        "status_code": 200, "headers": {}, "body": {}
    })

    with pytest.raises(ValueError, match="GOOGLE_ADS_CUSTOMER_ID_MUST_BE_10_DIGITS"):
        service.request_for_customer(
            "GET", "12345", "campaigns", access_token="oauth-access-token"
        )
    with pytest.raises(ValueError, match="GOOGLE_ADS_LOGIN_CUSTOMER_ID_MUST_BE_10_DIGITS"):
        service.request_for_customer(
            "GET",
            "1234567890",
            "campaigns",
            access_token="oauth-access-token",
            login_customer_id="manager-id",
        )
    with pytest.raises(ValueError, match="GOOGLE_ADS_METHOD_PATH_REQUIRED"):
        service.request_for_customer(
            "GET", "1234567890", " ", access_token="oauth-access-token"
        )
    with pytest.raises(ValueError, match="GOOGLE_ADS_CUSTOMER_PATH_MUST_NOT_DUPLICATE_CUSTOMER_ID"):
        service.request_for_customer(
            "GET", "1234567890", "customers/9999999999/campaigns",
            access_token="oauth-access-token"
        )


def test_google_business_profile_uses_business_manage_scope_and_allowlisted_hosts():
    from .google_business_profile_api_ecosystem.service import (
        API_ROOTS,
        BUSINESS_PROFILE_OAUTH_SCOPE,
        GoogleBusinessProfileAPIService,
    )

    assert BUSINESS_PROFILE_OAUTH_SCOPE == "https://www.googleapis.com/auth/business.manage"
    assert set(API_ROOTS) == {
        "business_information", "account_management", "performance",
        "notifications", "legacy",
    }
    assert all(root.startswith("https://") for root in API_ROOTS.values())
    service = GoogleBusinessProfileAPIService(
        transport=lambda *args: {"status_code": 200, "headers": {}, "body": {}}
    )
    assert service.status()["live_connection_verified"] is False


def test_google_business_profile_routes_account_list_with_oauth_bearer():
    from .google_business_profile_api_ecosystem.service import GoogleBusinessProfileAPIService

    captured = {}

    def fake_transport(method, url, headers, body, timeout):
        captured.update(method=method, url=url, headers=headers, body=body)
        return {"status_code": 200, "headers": {}, "body": {"accounts": []}}

    service = GoogleBusinessProfileAPIService(transport=fake_transport)
    result = service.list_accounts(access_token="business-profile-token", page_size=20)

    assert result == {"accounts": []}
    assert captured["method"] == "GET"
    assert captured["url"] == (
        "https://mybusinessaccountmanagement.googleapis.com/v1/accounts?pageSize=20"
    )
    assert captured["headers"]["Authorization"] == "Bearer business-profile-token"


def test_google_business_profile_lists_locations_with_read_mask():
    from urllib.parse import parse_qs, urlsplit
    from .google_business_profile_api_ecosystem.service import GoogleBusinessProfileAPIService

    captured = {}

    def fake_transport(method, url, headers, body, timeout):
        captured.update(url=url, headers=headers)
        return {"status_code": 200, "headers": {}, "body": {"locations": []}}

    service = GoogleBusinessProfileAPIService(transport=fake_transport)
    service.list_locations(
        "123456789",
        access_token="business-profile-token",
        read_mask="name,title",
        page_size=20,
    )

    parsed = urlsplit(captured["url"])
    assert parsed.netloc == "mybusinessbusinessinformation.googleapis.com"
    assert parsed.path == "/v1/accounts/123456789/locations"
    assert parse_qs(parsed.query) == {"readMask": ["name,title"], "pageSize": ["20"]}
    assert captured["headers"]["Authorization"] == "Bearer business-profile-token"


def test_google_business_profile_rejects_unknown_hosts_and_invalid_account_inputs():
    import pytest
    from .google_business_profile_api_ecosystem.service import GoogleBusinessProfileAPIService

    service = GoogleBusinessProfileAPIService(
        transport=lambda *args: {"status_code": 200, "headers": {}, "body": {}}
    )
    with pytest.raises(ValueError, match="GOOGLE_BUSINESS_PROFILE_API_SURFACE_NOT_SUPPORTED"):
        service.request_for_api(
            "attacker", "GET", "accounts", access_token="token"
        )
    with pytest.raises(ValueError, match="GOOGLE_BUSINESS_PROFILE_ACCOUNT_ID_INVALID"):
        service.list_locations("../attacker", access_token="token")
    with pytest.raises(ValueError, match="GOOGLE_BUSINESS_PROFILE_READ_MASK_REQUIRED"):
        service.list_locations("123", access_token="token", read_mask=" ")
    with pytest.raises(ValueError, match="GOOGLE_BUSINESS_PROFILE_PAGE_SIZE_OUT_OF_RANGE"):
        service.list_accounts(access_token="token", page_size=0)


def test_google_analytics_run_report_uses_ga4_data_api_and_readonly_oauth():
    from .google_analytics_api_ecosystem.service import (
        ANALYTICS_READONLY_SCOPE,
        GoogleAnalyticsAPIService,
    )

    captured = {}

    def fake_transport(method, url, headers, body, timeout):
        captured.update(method=method, url=url, headers=headers, body=body)
        return {"status_code": 200, "headers": {}, "body": {"rowCount": 0, "rows": []}}

    service = GoogleAnalyticsAPIService(transport=fake_transport)
    result = service.run_report(
        "123456789",
        {
            "dateRanges": [{"startDate": "7daysAgo", "endDate": "yesterday"}],
            "metrics": [{"name": "activeUsers"}],
        },
        access_token="analytics-read-token",
    )

    assert ANALYTICS_READONLY_SCOPE == "https://www.googleapis.com/auth/analytics.readonly"
    assert result == {"rowCount": 0, "rows": []}
    assert captured["method"] == "POST"
    assert captured["url"] == (
        "https://analyticsdata.googleapis.com/v1beta/properties/123456789:runReport"
    )
    assert captured["headers"]["Authorization"] == "Bearer analytics-read-token"
    assert b"activeUsers" in captured["body"]


def test_google_analytics_admin_lists_accounts_and_properties():
    from urllib.parse import parse_qs, urlsplit
    from .google_analytics_api_ecosystem.service import GoogleAnalyticsAPIService

    captured = []

    def fake_transport(method, url, headers, body, timeout):
        captured.append((method, url, headers, body))
        return {"status_code": 200, "headers": {}, "body": {"accounts": [], "properties": []}}

    service = GoogleAnalyticsAPIService(transport=fake_transport)
    service.list_accounts(
        access_token="analytics-token", page_size=200, show_deleted=True
    )
    service.list_properties(
        "123456",
        access_token="analytics-token",
        page_size=50,
        page_token="next-page",
        show_deleted=True,
    )

    assert captured[0][0] == "GET"
    assert captured[0][1] == (
        "https://analyticsadmin.googleapis.com/v1beta/accounts?pageSize=200&showDeleted=true"
    )
    assert captured[0][2]["Authorization"] == "Bearer analytics-token"
    parsed = urlsplit(captured[1][1])
    assert parsed.netloc == "analyticsadmin.googleapis.com"
    assert parsed.path == "/v1beta/properties"
    assert parse_qs(parsed.query) == {
        "filter": ["parent:accounts/123456"],
        "pageSize": ["50"],
        "pageToken": ["next-page"],
        "showDeleted": ["true"],
    }


def test_google_analytics_rejects_invalid_property_account_and_pagination_inputs():
    import pytest
    from .google_analytics_api_ecosystem.service import GoogleAnalyticsAPIService

    service = GoogleAnalyticsAPIService(
        transport=lambda *args: {"status_code": 200, "headers": {}, "body": {}}
    )
    with pytest.raises(ValueError, match="GOOGLE_ANALYTICS_PROPERTY_ID_INVALID"):
        service.run_report(
            "properties/123", {"metrics": [{"name": "activeUsers"}]},
            access_token="token",
        )
    with pytest.raises(ValueError, match="GOOGLE_ANALYTICS_REPORT_REQUEST_MUST_BE_NONEMPTY_OBJECT"):
        service.run_report("123", {}, access_token="token")
    with pytest.raises(ValueError, match="GOOGLE_ANALYTICS_ACCOUNT_ID_INVALID"):
        service.list_properties("../123", access_token="token")
    with pytest.raises(ValueError, match="GOOGLE_ANALYTICS_PAGE_SIZE_OUT_OF_RANGE"):
        service.list_accounts(access_token="token", page_size=201)
    with pytest.raises(ValueError, match="GOOGLE_ANALYTICS_PAGE_TOKEN_INVALID"):
        service.list_accounts(access_token="token", page_token=" ")
    with pytest.raises(ValueError, match="GOOGLE_ANALYTICS_SHOW_DELETED_MUST_BE_BOOLEAN"):
        service.list_accounts(access_token="token", show_deleted="true")


def test_google_analytics_api_surface_and_live_status_are_not_overclaimed():
    import pytest
    from .google_analytics_api_ecosystem.manager import get_manager
    from .google_analytics_api_ecosystem.service import (
        API_ROOTS,
        GoogleAnalyticsAPIService,
    )

    assert API_ROOTS["data"] == "https://analyticsdata.googleapis.com/v1beta"
    assert API_ROOTS["admin"] == "https://analyticsadmin.googleapis.com/v1beta"
    status = get_manager().status()
    assert status["api_status"] == "VERIFIED_OFFICIAL_API"
    assert status["live_connection_verified"] is False
    service = GoogleAnalyticsAPIService(
        transport=lambda *args: {"status_code": 200, "headers": {}, "body": {}}
    )
    with pytest.raises(ValueError, match="GOOGLE_ANALYTICS_API_SURFACE_NOT_SUPPORTED"):
        service._request_surface(
            "unknown", "GET", "accounts", access_token="token"
        )
    assert service.status()["live_connection_verified"] is False

def test_google_search_console_lists_sites_with_readonly_oauth():
    from .google_search_console_api_ecosystem.service import (
        SEARCH_CONSOLE_READONLY_SCOPE,
        GoogleSearchConsoleAPIService,
    )

    captured = {}

    def fake_transport(method, url, headers, body, timeout):
        captured.update(method=method, url=url, headers=headers, body=body)
        return {"status_code": 200, "headers": {}, "body": {"siteEntry": []}}

    service = GoogleSearchConsoleAPIService(transport=fake_transport)
    result = service.list_sites(access_token="search-console-token")

    assert SEARCH_CONSOLE_READONLY_SCOPE == "https://www.googleapis.com/auth/webmasters.readonly"
    assert result == {"siteEntry": []}
    assert captured["method"] == "GET"
    assert captured["url"] == "https://www.googleapis.com/webmasters/v3/sites"
    assert captured["headers"]["Authorization"] == "Bearer search-console-token"


def test_google_search_console_queries_analytics_with_encoded_site_and_bounded_rows():
    import json
    from .google_search_console_api_ecosystem.service import GoogleSearchConsoleAPIService

    captured = {}

    def fake_transport(method, url, headers, body, timeout):
        captured.update(method=method, url=url, headers=headers, body=body)
        return {"status_code": 200, "headers": {}, "body": {"rows": []}}

    service = GoogleSearchConsoleAPIService(transport=fake_transport)
    request = {
        "startDate": "2026-11-01",
        "endDate": "2026-11-30",
        "dimensions": ["query", "page"],
        "rowLimit": 25000,
        "startRow": 25000,
    }
    result = service.query_search_analytics(
        "https://example.com/",
        request,
        access_token="search-console-token",
    )

    assert result == {"rows": []}
    assert captured["method"] == "POST"
    assert captured["url"] == (
        "https://www.googleapis.com/webmasters/v3/sites/"
        "https%3A%2F%2Fexample.com%2F/searchAnalytics/query"
    )
    assert captured["headers"]["Authorization"] == "Bearer search-console-token"
    assert json.loads(captured["body"].decode("utf-8")) == request


def test_google_search_console_lists_sitemaps_and_inspects_indexed_url():
    import json
    from urllib.parse import parse_qs, urlsplit
    from .google_search_console_api_ecosystem.service import GoogleSearchConsoleAPIService

    captured = []

    def fake_transport(method, url, headers, body, timeout):
        captured.append((method, url, headers, body))
        return {"status_code": 200, "headers": {}, "body": {"sitemap": []}}

    service = GoogleSearchConsoleAPIService(transport=fake_transport)
    service.list_sitemaps(
        "sc-domain:example.com",
        access_token="search-console-token",
        sitemap_index="https://example.com/sitemap_index.xml",
    )
    service.inspect_url(
        "https://example.com/page",
        "sc-domain:example.com",
        access_token="search-console-token",
    )

    sitemap = urlsplit(captured[0][1])
    assert captured[0][0] == "GET"
    assert sitemap.netloc == "www.googleapis.com"
    assert sitemap.path == (
        "/webmasters/v3/sites/sc-domain%3Aexample.com/sitemaps"
    )
    assert parse_qs(sitemap.query) == {
        "sitemapIndex": ["https://example.com/sitemap_index.xml"]
    }
    assert captured[1][0] == "POST"
    assert captured[1][1] == (
        "https://searchconsole.googleapis.com/v1/urlInspection/index:inspect"
    )
    assert captured[1][2]["Authorization"] == "Bearer search-console-token"
    assert json.loads(captured[1][3].decode("utf-8")) == {
        "inspectionUrl": "https://example.com/page",
        "siteUrl": "sc-domain:example.com",
        "languageCode": "en-US",
    }


def test_google_search_console_rejects_invalid_inputs_and_unknown_surfaces():
    import pytest
    from .google_search_console_api_ecosystem.service import GoogleSearchConsoleAPIService

    service = GoogleSearchConsoleAPIService(
        transport=lambda *args: {"status_code": 200, "headers": {}, "body": {}}
    )
    with pytest.raises(ValueError, match="GOOGLE_SEARCH_CONSOLE_SITE_URL_INVALID"):
        service.get_site("../attacker", access_token="token")
    with pytest.raises(ValueError, match="GOOGLE_SEARCH_CONSOLE_DATE_RANGE_INVALID"):
        service.query_search_analytics(
            "sc-domain:example.com",
            {"startDate": "2026-12-02", "endDate": "2026-12-01"},
            access_token="token",
        )
    with pytest.raises(ValueError, match="GOOGLE_SEARCH_CONSOLE_DATE_RANGE_INVALID"):
        service.query_search_analytics(
            "sc-domain:example.com",
            {"startDate": "20261201", "endDate": "2026-12-02"},
            access_token="token",
        )
    with pytest.raises(ValueError, match="GOOGLE_SEARCH_CONSOLE_INSPECTION_URL_OUTSIDE_PROPERTY"):
        service.inspect_url(
            "https://attacker.example/page",
            "sc-domain:example.com",
            access_token="token",
        )
    with pytest.raises(ValueError, match="GOOGLE_SEARCH_CONSOLE_ROW_LIMIT_OUT_OF_RANGE"):
        service.query_search_analytics(
            "sc-domain:example.com",
            {"startDate": "2026-12-01", "endDate": "2026-12-02", "rowLimit": 25001},
            access_token="token",
        )
    with pytest.raises(ValueError, match="GOOGLE_SEARCH_CONSOLE_API_SURFACE_NOT_SUPPORTED"):
        service._request_surface(
            "attacker", "GET", "sites", access_token="token"
        )

def test_google_search_console_manager_separates_official_api_from_live_status():
    from .google_search_console_api_ecosystem.manager import get_manager

    status = get_manager().status()
    assert status["api_status"] == "VERIFIED_OFFICIAL_API"
    assert status["implementation_status"] == "READ_ONLY_REST_ADAPTER_IMPLEMENTED"
    assert status["required_oauth_scope"] == (
        "https://www.googleapis.com/auth/webmasters.readonly"
    )
    assert status["live_connection_verified"] is False



# An explicit inventory prevents a missing scope file from silently dropping its test.
@pytest.mark.parametrize("folder", [
    "google_ad_manager_api_ecosystem",
    "google_admob_api_ecosystem",
    "google_ads_api_ecosystem",
    "google_adsense_api_ecosystem",
    "google_analytics_api_ecosystem",
    "google_android_api_ecosystem",
    "google_android_enterprise_api_ecosystem",
    "google_authenticator_api_ecosystem",
    "google_blogger_api_ecosystem",
    "google_business_profile_api_ecosystem",
    "google_chat_api_ecosystem",
    "google_chrome_api_ecosystem",
    "google_chromeos_api_ecosystem",
    "google_classroom_api_ecosystem",
    "google_cloud_api_ecosystem",
    "google_docs_api_ecosystem",
    "google_earth_api_ecosystem",
    "google_family_link_api_ecosystem",
    "google_firebase_api_ecosystem",
    "google_fit_api_ecosystem",
    "google_fitbit_api_ecosystem",
    "google_flights_api_ecosystem",
    "google_flutter_api_ecosystem",
    "google_fonts_api_ecosystem",
    "google_forms_api_ecosystem",
    "google_home_api_ecosystem",
    "google_keep_api_ecosystem",
    "google_maps_api_ecosystem",
    "google_maps_platform_api_ecosystem",
    "google_meet_api_ecosystem",
    "google_nest_api_ecosystem",
    "google_news_api_ecosystem",
    "google_one_api_ecosystem",
    "google_pay_api_ecosystem",
    "google_photos_api_ecosystem",
    "google_pixel_api_ecosystem",
    "google_play_api_ecosystem",
    "google_search_api_ecosystem",
    "google_search_console_api_ecosystem",
    "google_sheets_api_ecosystem",
    "google_shopping_api_ecosystem",
    "google_sites_api_ecosystem",
    "google_slides_api_ecosystem",
    "google_tasks_api_ecosystem",
    "google_tensorflow_api_ecosystem",
    "google_translate_api_ecosystem",
    "google_trends_api_ecosystem",
    "google_tv_api_ecosystem",
    "google_voice_api_ecosystem",
    "google_wallet_api_ecosystem",
    "google_waze_api_ecosystem",
    "google_wear_os_api_ecosystem",
    "google_youtube_api_ecosystem",
    "google_youtube_kids_api_ecosystem",
    "google_youtube_music_api_ecosystem",
])
def test_product_api_scope(folder):
    import json

    path = Path(__file__).resolve().parent / folder / "catalog_scope.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    assert data["product"]["name"]
    assert data["official_sources"]
    mapped = {
        "google_ads_api_ecosystem": {"api"},
        "google_search_console_api_ecosystem": {"api"},
        "google_analytics_api_ecosystem": {"data_api", "admin_api"},
        "google_business_profile_api_ecosystem": {
            "account_management", "business_information", "performance", "notifications", "legacy",
        },
    }
    if folder in mapped:
        assert data["mapping_status"] == "OFFICIAL_TECHNICAL_EVIDENCE_FOUND"
        assert sorted(data["ecosystem"]) == sorted(mapped[folder])
        assert any(
            source.get("source_owner") == "Google"
            and source.get("url", "").startswith("https://developers.google.com/")
            and source.get("evidence")
            for source in data["official_sources"]
        )
    else:
        assert data["mapping_status"] == "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED"
        assert data["ecosystem"] == ["api"]
