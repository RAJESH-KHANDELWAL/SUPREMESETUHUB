"""Tests for the STORAGE official Google data view."""
from pathlib import Path
import importlib.util

SPEC = importlib.util.spec_from_file_location(
    "google_storage___official_data_manager", Path(__file__).with_name("manager.py")
)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)

def test_domain_scope_and_count_policy():
    status = MODULE.get_status()
    assert status["provider"] == "Google"
    assert status["domain"] == "storage"
    assert status["classification_is_repository_defined"] is True
    assert status["global_google_product_total"] is None

def test_manager_reads_canonical_google_source_registry():
    status = MODULE.get_status()
    assert status["source_registry_scope"] == "STORAGE_CURATED_SOURCE_VIEW"
    assert status["official_source_count"] == 6
    assert status["official_source_count"] == len(status["official_sources"])
    assert all(source["url"].startswith("https://") for source in status["official_sources"])
    assert status["live_sync_performed"] is False
