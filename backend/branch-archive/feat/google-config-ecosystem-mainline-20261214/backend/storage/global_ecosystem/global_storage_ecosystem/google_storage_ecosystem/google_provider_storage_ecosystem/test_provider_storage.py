"""Contract tests for Google Provider STORAGE official sources."""
import importlib.util
from pathlib import Path
SPEC = importlib.util.spec_from_file_location("google_provider_storage_manager", Path(__file__).with_name("manager.py"))
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)

def test_only_google_official_storage_sources_are_exposed():
    status = MODULE.get_status()
    assert status["provider"] == "Google"
    assert status["repository_layer"] == "STORAGE"
    assert status["official_source_count"] == 4
    assert all(s["source_owner"] in {"Google", "Google Cloud"} for s in status["official_sources"])
    assert all(s["url"].startswith("https://") for s in status["official_sources"])

def test_repository_and_system_metadata_are_not_provider_data():
    status = MODULE.get_status()
    assert status["official_google_taxonomy"] is False
    assert status["repository_or_ci_data_included"] is False
    assert status["network_access_performed"] is False
    assert status["live_storage_connection_verified"] is False
    assert status["storage_operations_enabled"] is False

def test_rejects_non_google_host():
    bad = {"provider":"Google","repository_layer":"STORAGE","official_google_taxonomy":False,
      "sources":[{"id":"bad","title":"bad","url":"https://github.com/a","source_owner":"Google",
      "source_type":"official","storage_area":"object","evidence_scope":"test"}]}
    try: MODULE._validate(bad)
    except ValueError as exc: assert "NON_OFFICIAL_GOOGLE_STORAGE_SOURCE" in str(exc)
    else: raise AssertionError("Non-Google source accepted")
