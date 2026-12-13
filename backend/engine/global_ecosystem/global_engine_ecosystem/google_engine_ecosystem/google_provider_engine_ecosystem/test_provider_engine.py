"""Offline contract tests for Google Provider ENGINE official data."""
import importlib.util
from pathlib import Path
MODULE_PATH = Path(__file__).with_name("manager.py")
SPEC = importlib.util.spec_from_file_location("google_provider_engine_manager", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)

def test_only_google_owned_official_sources_and_services_are_exposed():
    status = MODULE.get_status()
    assert status["provider"] == "Google"
    assert status["repository_layer"] == "ENGINE"
    assert status["official_source_count"] == len(status["official_sources"]) == 9
    assert status["official_engine_service_count"] == len(status["official_engine_services"]) == 8
    assert all(row["source_owner"] == "Google" for row in status["official_sources"])
    assert all(row["source_owner"] == "Google" for row in status["official_engine_services"])
    assert all(row["url"].startswith("https://") for row in status["official_sources"])
    assert all(row["official_source_url"].startswith("https://") for row in status["official_engine_services"])

def test_repository_infrastructure_is_not_provider_data():
    status = MODULE.get_status()
    assert status["repository_or_ci_data_included"] is False
    assert status["official_google_taxonomy"] is False
    assert status["network_access_performed"] is False
    assert status["live_engine_connection_verified"] is False

def test_rejects_non_google_hosts():
    data = {"provider":"Google","repository_layer":"ENGINE","official_google_taxonomy":False,"sources":[{"id":"bad","title":"Bad","url":"https://github.com/example","source_owner":"Google","source_type":"official","engine_area":"compute","evidence_scope":"test"}]}
    try:
        MODULE._validate_sources(data)
    except ValueError as exc:
        assert "NON_OFFICIAL_GOOGLE_SOURCE_URL" in str(exc)
    else:
        raise AssertionError("Non-Google host was accepted")
