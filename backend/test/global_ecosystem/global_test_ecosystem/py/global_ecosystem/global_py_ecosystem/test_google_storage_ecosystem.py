"""Python regression tests for the independent Google Storage ecosystem."""
from backend.storage.global_ecosystem.global_storage_ecosystem.google_storage_ecosystem.manager import get_manager


def test_google_storage_manager_reports_google_storage_layer(tmp_path):
    manager = get_manager(tmp_path)
    status = manager.status()
    assert status["provider"] == "Google"
    assert status["layer"] == "STORAGE"
    assert status["ecosystem"] == "GOOGLE STORAGE ECOSYSTEM"
    assert status["adapter"] == "LocalJSONStore"
    assert status["provider_cloud_connection_verified"] is False


def test_google_storage_manager_persists_records_within_configured_root(tmp_path):
    manager = get_manager(tmp_path)
    result = manager.put("catalog", "google-products", {"provider": "Google", "ready": True})
    assert result["stored"] is True
    assert manager.get("catalog", "google-products") == {"provider": "Google", "ready": True}
    assert manager.list_keys("catalog") == ["google-products"]
    assert manager.delete("catalog", "google-products") is True
    assert manager.get("catalog", "google-products") is None


def test_google_storage_manager_rejects_unsafe_record_paths(tmp_path):
    manager = get_manager(tmp_path)
    import pytest
    with pytest.raises(ValueError, match="INVALID_STORAGE_NAMESPACE"):
        manager.put("../outside", "record", {"unsafe": True})


def test_google_storage_official_catalog_snapshot_round_trip(tmp_path):
    manager = get_manager(tmp_path)
    result = manager.save_official_catalog_snapshot(
        "snapshot-google-products",
        {
            "provider": "GOOGLE",
            "sources": [{"url": "https://about.google/products/"}],
            "counts": {"products": 1},
            "ready_for_storage": True,
        },
    )
    assert result["snapshot_id"] == "snapshot-google-products"
    assert len(result["payload_sha256"]) == 64
