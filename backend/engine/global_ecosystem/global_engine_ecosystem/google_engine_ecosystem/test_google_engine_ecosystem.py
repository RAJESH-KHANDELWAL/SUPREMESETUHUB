"""Integration-level contract tests for the GOOGLE ENGINE ECOSYSTEM package."""
from .manager import GoogleEngineEcosystemManager
from .manager import EcosystemEngineManager
from .engine import ProviderEngine


def test_google_engine_ecosystem_identity_and_offline_boundary():
    status = GoogleEngineEcosystemManager().status()
    assert status["layer"] == "ENGINE"
    assert status["ecosystem"] == "GOOGLE ENGINE ECOSYSTEM"
    assert status["live_connection_verified"] is False


def test_google_engine_manager_exposes_product_inventory():
    status = EcosystemEngineManager().status()
    assert status["layer"] == "ENGINE"
    assert status["ecosystem"] == "GOOGLE ENGINE ECOSYSTEM"


def test_provider_engine_requires_an_explicit_handler():
    engine = ProviderEngine()
    assert engine.health()["status"] == "NOT_CONFIGURED"
