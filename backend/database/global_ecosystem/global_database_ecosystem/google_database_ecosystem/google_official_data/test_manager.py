"""Tests for the DATABASE official Google data view."""
import json
from pathlib import Path
import importlib.util

SPEC = importlib.util.spec_from_file_location(
    "google_database___official_data_manager", Path(__file__).with_name("manager.py")
)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODULE)

def test_domain_scope_and_count_policy():
    status = MODULE.get_status()
    assert status["provider"] == "Google"
    assert status["domain"] == "database"
    assert status["classification_is_repository_defined"] is True
    assert status["global_google_product_total"] is None

def test_manager_reads_canonical_google_source_registry():
    status = MODULE.get_status()
    registry = Path(__file__).resolve().parents[5] / "global_ecosystem/google_ecosystem/official_source_registry.json"
    sources = json.loads(registry.read_text(encoding="utf-8"))["sources"]
    assert sources and status["official_sources"] == sources
    assert status["official_source_count"] == len(sources)
    assert all(source["url"].startswith("https://") for source in status["official_sources"])
    assert status["live_sync_performed"] is False
