"""Offline-first metadata manager for Global Dashboard Ecosystem."""
from __future__ import annotations
from typing import Any
from .catalog import get_catalog

class GlobalDashboardEcosystemManager:
    NAME = "GLOBAL DASHBOARD ECOSYSTEM"

    def metadata(self) -> dict[str, Any]:
        return get_catalog()

    def validate_dashboard(self, record: dict[str, Any]) -> dict[str, Any]:
        if not isinstance(record, dict):
            raise TypeError("Dashboard record must be a dictionary.")
        dashboard_id = record.get("dashboard_id")
        title = record.get("title")
        if not isinstance(dashboard_id, str) or not dashboard_id.strip():
            raise ValueError("Dashboard record requires a non-empty dashboard_id.")
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Dashboard record requires a non-empty title.")
        widgets = record.get("widgets", [])
        if not isinstance(widgets, list):
            raise TypeError("Dashboard widgets must be a list.")
        return {
            "dashboard_id": dashboard_id.strip(),
            "title": title.strip(),
            "widget_count": len(widgets),
            "metadata_validated": True,
            "live_data_connection_verified": False,
        }

    def readiness(self) -> dict[str, Any]:
        catalog = get_catalog()
        return {
            "name": self.NAME,
            "architecture_ready": True,
            "runtime_ready": False,
            "production_ready": False,
            "live_data_connections_verified": False,
            "capability_count": len(catalog["capabilities"]),
            "status": "ARCHITECTURE_SCAFFOLD",
        }

def get_manager() -> GlobalDashboardEcosystemManager:
    return GlobalDashboardEcosystemManager()
