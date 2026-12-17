"""Tests for the STORAGE-specific official Google data view."""
import importlib.util
from pathlib import Path
SPEC = importlib.util.spec_from_file_location("google_storage___official_data_manager", Path(__file__).with_name("manager.py"))
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)

def test_domain_scope_and_count_policy():
    status = MODULE.get_status()
    assert status["provider"] == "Google"
    assert status["domain"] == "storage"
    assert status["classification_is_repository_defined"] is True
    assert status["global_google_product_total"] is None
    assert status["repository_or_ci_data_included"] is False

def test_only_storage_specific_google_official_sources_are_exposed():
    status = MODULE.get_status()
    assert status["official_source_count"] == 4
    assert {s["id"] for s in status["official_sources"]} == {
        "google_cloud_storage_docs", "google_cloud_storage_json_api",
        "google_drive_api_docs", "firebase_storage_docs"
    }
    assert all(s["source_owner"] in {"Google", "Google Cloud"} for s in status["official_sources"])
    assert all(s["url"].startswith("https://") for s in status["official_sources"])
    assert status["live_sync_performed"] is False
