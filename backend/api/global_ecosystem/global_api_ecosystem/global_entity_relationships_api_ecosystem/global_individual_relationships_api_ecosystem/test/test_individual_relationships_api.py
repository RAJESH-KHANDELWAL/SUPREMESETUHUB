from ..manager import get_manager

def test_individual_relationships_api_is_read_only():
    status = get_manager().status()
    assert status["success"] is True
    assert status["write_api_enabled"] is False
    assert status["live_external_integration_verified"] is False
