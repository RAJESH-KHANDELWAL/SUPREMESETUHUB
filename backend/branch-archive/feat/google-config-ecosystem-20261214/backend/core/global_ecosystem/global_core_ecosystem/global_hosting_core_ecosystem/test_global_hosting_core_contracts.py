def test_hosting_core_status_is_explicit():
    from .service import hosting_core_status
    assert hosting_core_status()["status"] == "STRUCTURE_READY"
    assert hosting_core_status()["live_connections"] == "NOT_VERIFIED"
