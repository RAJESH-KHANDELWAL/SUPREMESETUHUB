"""Provider-neutral capability catalog for Global Dashboard Ecosystem."""

ECOSYSTEM_ID = "global.dashboard"
ECOSYSTEM_NAME = "Global Dashboard Ecosystem"
ECOSYSTEM_PATH = "backend/dashboard/global_ecosystem/global_dashboard_ecosystem"
STATUS = "architecture_scaffold"
LIVE_DATA_CONNECTIONS_VERIFIED = False

CAPABILITIES = (
    "dashboard_registry", "layouts", "pages", "templates", "widgets",
    "charts", "tables", "kpi_views", "data_source_references",
    "tenant_isolation", "role_based_access", "filters", "saved_views",
    "audit_history", "versioning", "accessibility", "responsive_layouts",
    "export_boundary", "scheduled_report_boundary", "health_validation",
)

def get_catalog() -> dict:
    return {
        "ecosystem_id": ECOSYSTEM_ID,
        "name": ECOSYSTEM_NAME,
        "path": ECOSYSTEM_PATH,
        "status": STATUS,
        "live_data_connections_verified": LIVE_DATA_CONNECTIONS_VERIFIED,
        "capabilities": list(CAPABILITIES),
    }
