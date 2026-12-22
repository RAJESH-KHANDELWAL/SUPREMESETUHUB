"""Tests for the SERVER official Google data view."""
from __future__ import annotations
from pathlib import Path
import importlib.util

MODULE_PATH = Path(__file__).with_name("manager.py")
SPEC = importlib.util.spec_from_file_location("google_server_official_data_manager", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)

def test_domain_scope_is_explicit():
    status = MODULE.get_status()
    assert status["provider"] == "Google"
    assert status["domain"] == "server"
    assert status["classification_is_repository_defined"] is True
    assert status["global_google_product_total"] is None

def test_manager_references_canonical_google_sources():
    status = MODULE.get_status()
    assert status["official_source_count"] >= 1
    assert all(source.get("url", "").startswith("https://") for source in status["official_sources"])
    assert status["live_sync_performed"] is False
