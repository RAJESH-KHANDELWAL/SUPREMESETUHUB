"""Top-level test entrypoint for GLOBAL ENTITY RELATIONSHIPS API ECOSYSTEM."""
from pathlib import Path
from ..category_loader import inspect_category_packages
from .. import service


def test_api_ecosystem_discovers_all_38_categories():
    result = inspect_category_packages()
    assert result["success"] is True
    assert result["count"] == 38
    assert not result["missing_files"]


def test_api_registry_empty_state_is_safe(monkeypatch, tmp_path):
    monkeypatch.setattr(service, "DATA_PATH", tmp_path / "missing-registry.json")
    assert service.load_relationships() == []
