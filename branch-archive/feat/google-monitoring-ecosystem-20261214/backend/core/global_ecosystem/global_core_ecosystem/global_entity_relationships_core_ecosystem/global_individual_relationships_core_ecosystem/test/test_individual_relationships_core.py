from ..manager import get_manager
from ..service import list_domain_areas

def test_individual_relationships_core_catalog_is_available():
    status = get_manager().status()
    assert status["success"] is True
    assert status["persistence_enabled"] is False
    assert status["live_connection_verified"] is False
    assert list_domain_areas()
