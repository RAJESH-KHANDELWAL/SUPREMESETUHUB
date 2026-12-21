from pathlib import Path
from backend.api.dashboard import router as dashboard_router
from backend.api.app import app
from backend.user_interface.global_ecosystem.global_user_interface_ecosystem.global_dashboard_user_interface_ecosystem.catalog import get_catalog
from backend.user_interface.global_ecosystem.global_user_interface_ecosystem.global_dashboard_user_interface_ecosystem.manager import get_manager

def test_catalog_contract():
    c=get_catalog()
    assert c["ecosystem_id"]=="global.dashboard.user_interface"
    assert c["frontend_assets_present"] is True and c["api_integration_configured"] is True
    assert c["frontend_rendering_verified"] is False
    assert {"api_data_binding","metric_cards","bar_chart_visualization","responsive_breakpoints","accessibility_metadata"} <= set(c["capabilities"])

def test_layout_validation():
    r=get_manager().validate_layout({"layout_id":"main","title":"Main Dashboard","theme":"dark","navigation":[{"label":"Overview"}],"widgets":[{"id":"summary"}],"breakpoints":{"desktop":1200,"mobile":560}})
    assert r["metadata_validated"] is True and r["frontend_assets_present"] is True and r["widget_count"]==1

def test_invalid_theme_rejected():
    try: get_manager().validate_layout({"layout_id":"main","title":"Main","theme":"neon"})
    except ValueError: return
    raise AssertionError("Unsupported theme must be rejected.")

def test_frontend_and_api_routes():
    root=Path(__file__).resolve().parents[6]
    assert (root/"frontend/global-dashboard/index.html").is_file()
    assert (root/"frontend/global-dashboard/app.js").is_file()
    html=(root/"frontend/global-dashboard/index.html").read_text(encoding="utf-8")
    js=(root/"frontend/global-dashboard/app.js").read_text(encoding="utf-8")
    assert 'aria-live="polite"' in html and 'class="skip"' in html
    assert "/dashboard/summary" in js and "supreme_token" in js
    paths={r.path for r in app.routes}
    assert {"/api/v1/frontend/global-dashboard","/api/v1/frontend/global-dashboard/app.js","/dashboard/summary","/dashboard/health"} <= paths
    assert {"/dashboard/","/dashboard/summary","/dashboard/statistics","/dashboard/health","/dashboard/version"} <= {r.path for r in dashboard_router.routes}
