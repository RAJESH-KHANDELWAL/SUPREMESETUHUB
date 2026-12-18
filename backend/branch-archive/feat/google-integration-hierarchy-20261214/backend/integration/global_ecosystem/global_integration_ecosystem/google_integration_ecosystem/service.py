"""Offline-first Google integration capability and readiness service."""
from __future__ import annotations
import os
from .models import GoogleIntegrationConfig


class GoogleIntegrationEcosystem:
    NAME = "GOOGLE INTEGRATION ECOSYSTEM"
    CAPABILITIES = (
        "GOOGLE_OAUTH", "GMAIL", "GOOGLE_DRIVE", "GOOGLE_CALENDAR",
        "GOOGLE_WORKSPACE", "GOOGLE_CLOUD", "GOOGLE_CLOUD_DNS",
        "GOOGLE_CLOUD_STORAGE",
    )

    def __init__(self, config: GoogleIntegrationConfig | None = None):
        self.config = (config or GoogleIntegrationConfig()).validate()

    def metadata(self):
        return {
            "name": self.NAME,
            "capabilities": list(self.CAPABILITIES),
            "auth_modes": ["oauth", "service_account", "workload_identity"],
            "live_connection_verified": False,
        }

    def readiness(self):
        oauth_ready = all(os.getenv(key, "").strip() for key in (
            "GOOGLE_CLIENT_ID", "GOOGLE_CLIENT_SECRET", "GOOGLE_REDIRECT_URI"
        ))
        cloud_ready = bool(os.getenv("GOOGLE_CLOUD_PROJECT", "").strip()) and bool(
            os.getenv("GOOGLE_APPLICATION_CREDENTIALS", "").strip()
        )
        return {
            "name": self.NAME,
            "status": "CONFIGURED_NOT_VERIFIED" if oauth_ready or cloud_ready else "NEEDS_CONFIGURATION",
            "oauth_configuration_present": oauth_ready,
            "cloud_configuration_present": cloud_ready,
            "live_connection_verified": False,
            "secret_values_exposed": False,
        }
