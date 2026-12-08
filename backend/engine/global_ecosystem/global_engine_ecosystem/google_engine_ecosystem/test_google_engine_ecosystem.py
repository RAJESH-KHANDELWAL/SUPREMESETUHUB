"""Integration-level contract tests for the GOOGLE ENGINE ECOSYSTEM package."""
from .manager import GoogleEngineEcosystemManager
from .manager import EcosystemEngineManager
from .engine import ProviderEngine
from .structure_audit import audit_structure


def test_google_engine_ecosystem_identity_and_offline_boundary():
    status = GoogleEngineEcosystemManager().status()
    assert status["layer"] == "ENGINE"
    assert status["ecosystem"] == "GOOGLE ENGINE ECOSYSTEM"
    assert status["live_connection_verified"] is False


def test_google_engine_inventory_covers_core_and_supplemental_namespaces():
    status = EcosystemEngineManager().status()
    assert status["canonical_core_product_count"] == 129
    assert status["supplemental_engine_namespace_count"] == 18
    assert status["product_index_count"] == 147
    assert status["product_index_count"] > status["canonical_core_product_count"]


def test_google_engine_structure_audit_is_complete():
    audit = audit_structure()
    assert audit["folder_count"] == 147
    assert audit["index_canonical_core_product_count"] == 129
    assert audit["index_supplemental_namespace_count"] == 18
    assert audit["index_classification_issues"] == []
    assert audit["matrix_inventory_matches"] is True
    assert audit["index_inventory_matches"] is True, (
        "index audit diagnostics: "
        + repr({
            key: audit[key]
            for key in (
                "index_missing_folders", "index_untracked_folders",
                "index_duplicate_folders", "index_identity_mismatches",
                "index_mapping_status_mismatches", "index_live_status_mismatches",
                "scope_identity_mismatches", "scope_mapping_status_mismatches",
                "scope_live_status_mismatches", "scope_schema_issues",
                "scope_source_mismatches", "index_error",
            )
        })
    )
    assert audit["missing_package_files"] == {}
    assert audit["status"] == "ok"


def test_provider_engine_requires_an_explicit_handler():
    engine = ProviderEngine()
    assert engine.health()["status"] == "NOT_CONFIGURED"


def test_product_index_rejects_path_traversal_in_folder_names():
    from .product_catalog import _validate_index

    data = {
        "schema_version": "1.0.0",
        "provider": "Google",
        "layer": "ENGINE",
        "layer_package_count": 1,
        "official_directory_match_count": 0,
        "canonical_core_product_count": 1,
        "supplemental_engine_namespace_count": 0,
        "product_ecosystems": [{
            "product_id": "gmail",
            "product_name": "Gmail",
            "folder": "google_gmail_engine_ecosystem",
            "path": (
                "backend/engine/global_ecosystem/global_engine_ecosystem/"
                "google_engine_ecosystem/google_gmail_engine_ecosystem"
            ),
            "technical_mapping_status": "NOT_YET_VERIFIED",
            "live_connection_verified": False,
        }],
    }
    assert _validate_index(data)["layer"] == "ENGINE"

    data["product_ecosystems"][0]["folder"] = "google_../../outside_engine_ecosystem"
    data["product_ecosystems"][0]["path"] = (
        "backend/engine/global_ecosystem/global_engine_ecosystem/"
        "google_engine_ecosystem/google_../../outside_engine_ecosystem"
    )
    import pytest
    with pytest.raises(ValueError, match="INVALID_ENGINE_PRODUCT_FOLDER"):
        _validate_index(data)

    valid_data = {
        "schema_version": "1.0.0",
        "provider": "Google",
        "layer": "ENGINE",
        "layer_package_count": 0,
        "official_directory_match_count": 0,
        "canonical_core_product_count": 0,
        "supplemental_engine_namespace_count": 0,
        "product_ecosystems": [],
    }
    assert _validate_index(valid_data)["provider"] == "Google"

    missing_runtime_field = dict(valid_data)
    missing_runtime_field.pop("official_directory_match_count")
    with pytest.raises(ValueError, match="ENGINE_PRODUCT_INDEX_MISSING_FIELDS"):
        _validate_index(missing_runtime_field)

    invalid_provider = dict(valid_data, provider="Other")
    with pytest.raises(ValueError, match="UNEXPECTED_ENGINE_PRODUCT_INDEX_PROVIDER"):
        _validate_index(invalid_provider)

    invalid_directory_count = dict(valid_data, official_directory_match_count=1)
    with pytest.raises(ValueError, match="ENGINE_OFFICIAL_DIRECTORY_MATCH_COUNT_EXCEEDS_PACKAGE_COUNT"):
        _validate_index(invalid_directory_count)

    invalid_status = dict(valid_data)
    invalid_status["layer_package_count"] = 1
    invalid_status["canonical_core_product_count"] = 1
    invalid_status["product_ecosystems"] = [{
        "product_id": "gmail",
        "product_name": "Gmail",
        "folder": "google_gmail_engine_ecosystem",
        "path": (
            "backend/engine/global_ecosystem/global_engine_ecosystem/"
            "google_engine_ecosystem/google_gmail_engine_ecosystem"
        ),
        "technical_mapping_status": "UNKNOWN_STATUS",
        "live_connection_verified": False,
    }]
    with pytest.raises(ValueError, match="INVALID_ENGINE_TECHNICAL_MAPPING_STATUS"):
        _validate_index(invalid_status)

    malformed_status = dict(valid_data)
    malformed_status["layer_package_count"] = 1
    malformed_status["canonical_core_product_count"] = 1
    malformed_status["product_ecosystems"] = [{
        "product_id": "gmail",
        "product_name": "Gmail",
        "folder": "google_gmail_engine_ecosystem",
        "path": (
            "backend/engine/global_ecosystem/global_engine_ecosystem/"
            "google_engine_ecosystem/google_gmail_engine_ecosystem"
        ),
        "technical_mapping_status": [],
        "live_connection_verified": False,
    }]
    with pytest.raises(ValueError, match="INVALID_ENGINE_TECHNICAL_MAPPING_STATUS"):
        _validate_index(malformed_status)

    false_live_claim = dict(valid_data)
    false_live_claim["layer_package_count"] = 1
    false_live_claim["canonical_core_product_count"] = 1
    false_live_claim["product_ecosystems"] = [{
        "product_id": "gmail",
        "product_name": "Gmail",
        "folder": "google_gmail_engine_ecosystem",
        "path": (
            "backend/engine/global_ecosystem/global_engine_ecosystem/"
            "google_engine_ecosystem/google_gmail_engine_ecosystem"
        ),
        "technical_mapping_status": "LIVE_INTEGRATION_VERIFIED",
        "live_connection_verified": False,
    }]
    with pytest.raises(ValueError, match="ENGINE_LIVE_MAPPING_STATUS_REQUIRES_VERIFIED_CONNECTION"):
        _validate_index(false_live_claim)



def test_gmail_api_service_is_wired_to_product_engine_dispatch():
    from .api_adapters import build_gmail_engine

    class FakeGmailAPI:
        def __init__(self):
            self.sent = None

        def send_email(self, **kwargs):
            self.sent = kwargs
            return {"message_id": "offline-test"}

    service = FakeGmailAPI()
    engine = build_gmail_engine(service)
    assert engine.execute(
        "send_email",
        {"to": "test@example.com", "subject": "Test", "body": "Offline"},
    ) == {"message_id": "offline-test"}
    assert service.sent == {
        "to": "test@example.com",
        "subject": "Test",
        "body": "Offline",
        "cc": None,
    }
    assert engine.health()["live_connection_verified"] is False


def test_drive_api_service_uses_injected_token_provider_not_engine_payload():
    from .api_adapters import build_drive_engine

    class FakeDriveAPI:
        def __init__(self):
            self.request_args = None

        def request(self, method, path, **kwargs):
            self.request_args = (method, path, kwargs)
            return {"files": []}

    service = FakeDriveAPI()
    engine = build_drive_engine(service, lambda: "offline-token")
    assert engine.execute(
        "request",
        {"method": "GET", "path": "/files", "query": {"pageSize": 5}},
    ) == {"files": []}
    assert service.request_args == (
        "GET",
        "/files",
        {"access_token": "offline-token", "query": {"pageSize": 5}, "body": None},
    )
    import pytest
    with pytest.raises(ValueError, match="PAYLOAD_CONTAINS_UNSUPPORTED_FIELDS"):
        engine.execute(
            "request",
            {"method": "GET", "path": "/files", "access_token": "not-accepted"},
        )
    assert engine.health()["live_connection_verified"] is False


def test_manager_registers_only_explicitly_injected_google_api_services():
    class FakeGmailAPI:
        def send_email(self, **kwargs):
            return {"message_id": "offline-test"}

    manager = GoogleEngineEcosystemManager()
    assert manager.registry.count() == 0
    registered = manager.register_api_adapters(gmail_service=FakeGmailAPI())
    assert set(registered) == {"google.gmail"}
    assert manager.get("google.gmail") is registered["google.gmail"]
    assert registered["google.gmail"].health()["live_connection_verified"] is False


def test_drive_registration_requires_token_provider_before_registry_mutation():
    import pytest

    class FakeGmailAPI:
        def send_email(self, **kwargs):
            return {}

    class FakeDriveAPI:
        def request(self, method, path, **kwargs):
            return {}

    manager = GoogleEngineEcosystemManager()
    with pytest.raises(ValueError, match="DRIVE_ACCESS_TOKEN_PROVIDER_REQUIRED"):
        manager.register_api_adapters(
            gmail_service=FakeGmailAPI(),
            drive_service=FakeDriveAPI(),
        )
    assert manager.registry.count() == 0



def test_gmail_catalog_matches_the_limited_injected_engine_adapter():
    import json
    from pathlib import Path

    catalog = json.loads(
        Path(__file__).with_name("google_gmail_engine_ecosystem").joinpath("catalog_scope.json").read_text(encoding="utf-8")
    )
    boundary = catalog["execution_boundary"]
    assert boundary["adapter_status"] == "INJECTED_SEND_OPERATION_ADAPTER_IMPLEMENTED"
    assert boundary["live_connection_verified"] is False
    note = boundary["implementation_note"]
    assert "send-operation adapter" in note
    assert "does not create OAuth credentials" in note
    assert "live mailbox connection" in note


def test_gmail_engine_adapter_rejects_unsupported_operations_and_payload_fields():
    import pytest
    from .api_adapters import build_gmail_engine

    class FakeGmailAPI:
        def send_email(self, **kwargs):
            return {"message_id": "offline-test"}

    engine = build_gmail_engine(FakeGmailAPI())
    with pytest.raises(ValueError, match="GMAIL_ENGINE_OPERATION_NOT_SUPPORTED"):
        engine.execute("list_messages", {})
    with pytest.raises(ValueError, match="GMAIL_SEND_PAYLOAD_CONTAINS_UNSUPPORTED_FIELDS"):
        engine.execute(
            "send_email",
            {"to": "test@example.com", "subject": "Test", "body": "Offline", "access_token": "secret"},
        )
    with pytest.raises(ValueError, match="GMAIL_SEND_TO_REQUIRED"):
        engine.execute("send_email", {"to": " ", "subject": "Test", "body": "Offline"})
    assert engine.health()["live_connection_verified"] is False
