"""Google Identity and OAuth 2.0 API transport adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleIdentityOAuthAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Identity and OAuth 2.0"
    API_ROOT = "https://oauth2.googleapis.com"


APIService = GoogleIdentityOAuthAPIService
__all__ = ["GoogleIdentityOAuthAPIService", "APIService"]
