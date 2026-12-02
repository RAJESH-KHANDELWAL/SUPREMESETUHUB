"""Tests for the API adapter over the canonical CORE registry."""
from ..manager import get_manager

def test_api_adapter_reports_read_only_mode():
    status = get_manager().status()
    assert status["success"] is True
    assert status["api_mode"] == "READ_ONLY_ADAPTER"

def test_api_adapter_returns_curated_sources():
    result = get_manager().list_sources(jurisdiction="IN")
    assert result["success"] is True
    assert result["count"] >= 5
    assert all(item["jurisdiction"] == "IN" for item in result["records"])
