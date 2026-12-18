"""Google integration provider with secret-safe readiness reporting."""
from __future__ import annotations

import os
from typing import Any, Dict

from ..base import IntegrationProvider
from .readiness import provider_health


class GoogleProvider(IntegrationProvider):
    """Readiness adapter for Google OAuth, Workspace and Google Cloud APIs."""

    name = "GOOGLE"
    category = "PRODUCTIVITY_AND_CLOUD"

    def metadata(self) -> Dict[str, Any]:
        return {
            **super().metadata(),
            "capabilities": [
                "GOOGLE_OAUTH",
                "GMAIL",
                "GOOGLE_DRIVE",
                "GOOGLE_CALENDAR",
                "GOOGLE_WORKSPACE",
                "GOOGLE_CLOUD",
                "GOOGLE_CLOUD_DNS",
                "GOOGLE_CLOUD_STORAGE",
            ],
            "auth_methods": [
                "OAuth 2.0",
                "service account",
                "workload identity federation",
            ],
            "setup_guide": "docs/GOOGLE_MICROSOFT_AWS_APPLE_SETUP.md",
        }

    def health(self) -> Dict[str, Any]:
        oauth_keys = ("GOOGLE_CLIENT_ID", "GOOGLE_CLIENT_SECRET", "GOOGLE_REDIRECT_URI")
        cloud_keys = ("GOOGLE_CLOUD_PROJECT", "GOOGLE_APPLICATION_CREDENTIALS")
        oauth_configured = all(os.getenv(key, "").strip() for key in oauth_keys)
        cloud_configured = all(os.getenv(key, "").strip() for key in cloud_keys)
        configured = oauth_configured or cloud_configured

        required = list(oauth_keys)
        if not configured:
            required = [
                "GOOGLE_CLIENT_ID + GOOGLE_CLIENT_SECRET + GOOGLE_REDIRECT_URI",
                "or GOOGLE_CLOUD_PROJECT + GOOGLE_APPLICATION_CREDENTIALS",
            ]
        return provider_health(
            provider=self.name,
            category=self.category,
            configured=configured,
            auth_method="Google OAuth 2.0 / service account / workload identity",
            required_configuration=required,
            capabilities=[
                "GMAIL",
                "DRIVE",
                "CALENDAR",
                "WORKSPACE",
                "GOOGLE_CLOUD",
                "CLOUD_DNS",
                "CLOUD_STORAGE",
            ],
        )
