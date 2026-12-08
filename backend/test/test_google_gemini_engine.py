"""Tests for the independent Google Gemini ENGINE setup."""
import pytest

from backend.engine.global_ecosystem.global_engine_ecosystem.global_ai_engine_ecosystem.google_ai_engine_ecosystem import (
    ADAPTER_PROVIDER_ID,
    LAYER,
    PROVIDER_ID,
    GoogleGeminiEngine,
    GoogleGeminiEngineManager,
)


def test_google_gemini_engine_identity_and_default_state():
    engine = GoogleGeminiEngine()
    health = engine.health()
    assert LAYER == "ENGINE"
    assert PROVIDER_ID == "google"
    assert ADAPTER_PROVIDER_ID == "google_gemini"
    assert health["status"] == "NOT_CONFIGURED"
    assert health["live_connection_verified"] is False


def test_google_gemini_engine_requires_injected_handler():
    with pytest.raises(NotImplementedError, match="GOOGLE_GEMINI_HANDLER_NOT_CONFIGURED"):
        GoogleGeminiEngine().execute("generate", {"prompt": "hello"})


def test_google_gemini_engine_validates_operation_and_payload():
    engine = GoogleGeminiEngine(handler=lambda operation, payload: {"ok": True})
    with pytest.raises(ValueError, match="GOOGLE_GEMINI_OPERATION_NOT_SUPPORTED"):
        engine.execute("delete", {})
    with pytest.raises(ValueError, match="GOOGLE_GEMINI_PAYLOAD_MUST_BE_OBJECT"):
        engine.execute("generate", "not-an-object")


def test_google_gemini_manager_registers_and_executes_injected_handler():
    calls = []
    def handler(operation, payload):
        calls.append((operation, payload))
        return {"provider": "google", "result": "ok", "payload": payload}

    manager = GoogleGeminiEngineManager(handler=handler)
    assert manager.registry.list_ids() == ("google_gemini",)
    assert manager.status()["registered_count"] == 1
    result = manager.execute("generate", {"prompt": "hello"})
    assert result == {
        "provider": "google",
        "result": "ok",
        "payload": {"prompt": "hello"},
    }
    assert calls == [("generate", {"prompt": "hello"})]
    assert manager.status()["live_connection_verified"] is False


def test_google_gemini_registry_rejects_duplicate_registration():
    manager = GoogleGeminiEngineManager()
    with pytest.raises(ValueError, match="GOOGLE_GEMINI_ENGINE_ALREADY_REGISTERED"):
        manager.registry.register("google_gemini", GoogleGeminiEngine())
