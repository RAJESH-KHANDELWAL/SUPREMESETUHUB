"""Tests for the official-source reference registry."""
from ..catalog import SOURCES, get_source, list_sources, source_summary
from ..manager import get_manager

def test_source_ids_are_unique():
    ids = [item["source_id"] for item in SOURCES]
    assert len(ids) == len(set(ids))

def test_each_source_has_minimum_provenance_fields():
    required = {"source_id", "name", "authority_type", "jurisdiction", "domain", "identifier_system", "url", "access_method", "coverage_note", "live_connection_verified"}
    assert all(required.issubset(item) for item in SOURCES)

def test_urls_are_https_and_live_status_is_not_invented():
    assert all(item["url"].startswith("https://") for item in SOURCES)
    assert not any(item["live_connection_verified"] for item in SOURCES)

def test_aggregators_are_not_mislabeled_as_authorities():
    assert get_source("OPEN_CORPORATES")["authority_type"] == "AGGREGATOR_NON_GOVERNMENT"
    assert get_source("OPEN_SANCTIONS")["authority_type"] == "AGGREGATOR_NON_GOVERNMENT"

def test_manager_filters_and_summary():
    manager = get_manager()
    assert manager.list_sources(jurisdiction="IN")["count"] >= 5
    assert manager.status()["coverage_status"] == "CURATED_NON_EXHAUSTIVE_REFERENCE_CATALOG"
    assert source_summary()["source_count"] == len(list_sources())
