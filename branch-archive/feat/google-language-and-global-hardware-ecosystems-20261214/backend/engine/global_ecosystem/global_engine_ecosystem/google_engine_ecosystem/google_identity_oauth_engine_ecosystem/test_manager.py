"""Offline metadata checks for Google Identity and OAuth Engine namespace."""
from pathlib import Path
from .manager import GoogleProductEngineManager

def test_engine_namespace_is_metadata_only():
    status = GoogleProductEngineManager().status()
    assert status["layer"] == "ENGINE"
    assert status["engine_module_present"] is True
    assert status["live_connection_verified"] is False
    assert status["remote_workloads_executed"] == 0
