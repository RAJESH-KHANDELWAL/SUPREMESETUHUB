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
