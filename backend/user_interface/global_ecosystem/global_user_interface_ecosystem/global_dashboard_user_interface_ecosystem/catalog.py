ECOSYSTEM_ID = "global.dashboard.user_interface"
ECOSYSTEM_NAME = "Global Dashboard User Interface Ecosystem"
ECOSYSTEM_PATH = "backend/user_interface/global_ecosystem/global_user_interface_ecosystem/global_dashboard_user_interface_ecosystem"
STATUS = "architecture_scaffold"
FRONTEND_RENDERING_VERIFIED = False
CAPABILITIES = ("layout_registry", "page_registry", "navigation_metadata", "sidebar_metadata", "widget_declarations", "card_metadata", "table_metadata", "chart_metadata", "theme_preferences", "responsive_breakpoints", "accessibility_metadata", "locale_display_preferences", "layout_validation", "widget_validation")
def get_catalog() -> dict:
    return {"ecosystem_id": ECOSYSTEM_ID, "name": ECOSYSTEM_NAME, "path": ECOSYSTEM_PATH, "status": STATUS, "frontend_rendering_verified": FRONTEND_RENDERING_VERIFIED, "capabilities": list(CAPABILITIES)}
