from backend.engine.global_ecosystem.global_engine_ecosystem.adobe_engine_ecosystem.engine import ProviderEngine
from backend.engine.global_ecosystem.global_engine_ecosystem.adobe_engine_ecosystem.manager import EcosystemEngineManager

def test_adobe_provider_engine_requires_explicit_handler():
    engine = ProviderEngine()
    assert engine.health()["status"] == "NOT_CONFIGURED"
    try: engine.execute("probe", {})
    except NotImplementedError: pass
    else: raise AssertionError("Unconfigured Adobe engine must not execute.")

def test_adobe_provider_engine_dispatches_to_supplied_handler():
    engine = ProviderEngine(lambda op, payload: {"operation": op, "payload": payload})
    assert engine.execute("render", {"asset": "demo"}) == {"operation": "render", "payload": {"asset": "demo"}}

def test_adobe_engine_manager_reports_catalog():
    status = EcosystemEngineManager().status()
    assert status["layer"] == "ENGINE" and status["ecosystem"] == "ADOBE" and status["catalog_count"] > 0
