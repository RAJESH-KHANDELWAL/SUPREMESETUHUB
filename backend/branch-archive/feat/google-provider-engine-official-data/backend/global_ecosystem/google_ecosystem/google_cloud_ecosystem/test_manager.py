"""Offline contract tests for the Google Cloud cross-layer index."""
from backend.global_ecosystem.google_ecosystem.google_cloud_ecosystem.manager import (
    GoogleCloudCrossLayerManager,
    get_catalog_scope,
)

def test_cloud_index_points_to_three_existing_layers():
    status = GoogleCloudCrossLayerManager().status()
    assert set(status["layers"]) == {"cloud", "engine", "server"}
    assert status["all_layer_paths_present"] is True
    assert status["live_connection_verified"] is False

def test_cloud_index_uses_google_official_sources():
    scope = get_catalog_scope()
    assert all(item["source_owner"] == "Google Cloud" for item in scope["official_sources"])
