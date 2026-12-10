"""Offline tests for Google Gemini ENGINE lifecycle and execution."""
import pytest

from .engine import ProviderEngine
from .manager import GoogleProductEngineManager


def test_engine_namespace_is_metadata_only_by_default():
    status = GoogleProductEngineManager().status()
    assert status["layer"] == "ENGINE"
    assert status["engine_module_present"] is True
    assert status["provider_id"] == "google_gemini"
    assert status["status"] == "NOT_CONFIGURED"
    assert status["execution_enabled"] is False
    assert status["live_connection_verified"] is False
    assert status["remote_workloads_executed"] == 0


def test_unconfigured_engine_rejects_execution():
    with pytest.raises(NotImplementedError, match="GOOGLE_GEMINI_ENGINE_HANDLER_NOT_CONFIGURED"):
        GoogleProductEngineManager().execute("generate", {"prompt": "hello"})


def test_engine_validates_operation_and_payload():
    engine = ProviderEngine(handler=lambda operation, payload: {"ok": True})
    with pytest.raises(ValueError, match="GOOGLE_GEMINI_OPERATION_NOT_SUPPORTED"):
        engine.execute("delete", {})
    with pytest.raises(TypeError, match="GOOGLE_GEMINI_PAYLOAD_MUST_BE_OBJECT"):
        engine.execute("generate", "not-an-object")


def test_manager_executes_through_injected_handler():
    calls = []

    def handler(operation, payload):
        calls.append((operation, payload))
        return {"operation": operation, "payload": payload}

    manager = GoogleProductEngineManager(handler=handler)
    payload = {"prompt": "hello"}
    result = manager.execute(" GENERATE ", payload)

    assert result == {"operation": "generate", "payload": {"prompt": "hello"}}
    assert calls == [("generate", {"prompt": "hello"})]
    assert manager.status()["status"] == "READY"
    assert manager.status()["live_connection_verified"] is False
