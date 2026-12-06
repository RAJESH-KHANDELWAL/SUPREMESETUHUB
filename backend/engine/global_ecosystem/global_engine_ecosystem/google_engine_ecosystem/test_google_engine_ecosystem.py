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
    assert audit["index_inventory_matches"] is True
    assert audit["missing_package_files"] == {}
    assert audit["status"] == "ok"


def test_provider_engine_requires_an_explicit_handler():
    engine = ProviderEngine()
    assert engine.health()["status"] == "NOT_CONFIGURED"
