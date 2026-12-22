"""Validated, secret-free Google integration configuration contracts."""
from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class GoogleIntegrationConfig:
    project_id: str | None = None
    oauth_client_id: str | None = None
    redirect_uri: str | None = None
    auth_mode: str = "oauth"

    def validate(self):
        if self.auth_mode not in {"oauth", "service_account", "workload_identity"}:
            raise ValueError("Unsupported Google authentication mode")
        if self.project_id is not None and not self.project_id.strip():
            raise ValueError("project_id cannot be blank")
        if self.oauth_client_id is not None and not self.oauth_client_id.strip():
            raise ValueError("oauth_client_id cannot be blank")
        if self.redirect_uri is not None and not self.redirect_uri.startswith("https://"):
            raise ValueError("redirect_uri must use HTTPS")
        return self
