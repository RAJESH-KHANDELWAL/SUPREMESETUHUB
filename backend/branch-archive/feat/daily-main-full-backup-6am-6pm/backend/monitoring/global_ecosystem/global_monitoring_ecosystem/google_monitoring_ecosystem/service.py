"""Offline-first Google Cloud monitoring capability catalog."""
from __future__ import annotations
import os


class GoogleMonitoringEcosystem:
    NAME = "GOOGLE MONITORING ECOSYSTEM"
    CAPABILITIES = (
        "CLOUD_MONITORING_METRICS", "CLOUD_LOGGING", "CLOUD_TRACE",
        "ALERT_POLICIES", "UPTIME_CHECKS", "MONITORING_DASHBOARDS",
    )

    def metadata(self):
        return {
            "name": self.NAME,
            "provider": "GOOGLE_CLOUD",
            "capabilities": list(self.CAPABILITIES),
            "telemetry_collection_enabled": False,
            "live_connection_verified": False,
        }

    def readiness(self):
        project = os.getenv("GOOGLE_CLOUD_PROJECT", "").strip()
        credentials = os.getenv("GOOGLE_APPLICATION_CREDENTIALS", "").strip()
        return {
            "name": self.NAME,
            "status": "CONFIGURED_NOT_VERIFIED" if project and credentials else "NEEDS_CONFIGURATION",
            "project_configured": bool(project),
            "credentials_reference_configured": bool(credentials),
            "secret_values_exposed": False,
            "telemetry_collection_enabled": False,
            "live_connection_verified": False,
        }
