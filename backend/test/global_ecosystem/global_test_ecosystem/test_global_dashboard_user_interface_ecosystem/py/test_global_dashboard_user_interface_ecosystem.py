from backend.user_interface.global_ecosystem.global_user_interface_ecosystem.global_dashboard_user_interface_ecosystem.catalog import get_catalog
from backend.user_interface.global_ecosystem.global_user_interface_ecosystem.global_dashboard_user_interface_ecosystem.manager import get_manager
def test_catalog_contract():
    catalog=get_catalog()
    assert catalog["ecosystem_id"]=="global.dashboard.user_interface"
    assert catalog["status"]=="architecture_scaffold" and catalog["frontend_rendering_verified"] is False
    assert {"layout_registry","navigation_metadata","widget_declarations","theme_preferences","responsive_breakpoints"} <= set(catalog["capabilities"])
def test_layout_validation():
    result=get_manager().validate_layout({"layout_id":"main","title":"Main Dashboard","theme":"dark","navigation":[{"label":"Overview"}],"widgets":[{"id":"summary"}],"breakpoints":{"desktop":1200}})
    assert result["metadata_validated"] is True and result["widget_count"]==1
def test_invalid_theme_rejected():
    try: get_manager().validate_layout({"layout_id":"main","title":"Main","theme":"neon"})
    except ValueError: return
    raise AssertionError("Unsupported theme must be rejected.")
