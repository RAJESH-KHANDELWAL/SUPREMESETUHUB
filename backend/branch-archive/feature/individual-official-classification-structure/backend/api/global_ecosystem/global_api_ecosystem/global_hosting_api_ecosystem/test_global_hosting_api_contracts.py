def test_hosting_api_contract_status_is_explicit():
    from .service import hosting_api_status
    assert hosting_api_status()["status"] == "STRUCTURE_READY"
    assert hosting_api_status()["live_connections"] == "NOT_VERIFIED"
