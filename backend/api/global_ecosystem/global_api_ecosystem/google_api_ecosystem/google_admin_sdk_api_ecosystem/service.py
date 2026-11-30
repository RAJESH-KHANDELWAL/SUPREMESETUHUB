"""Google Admin SDK product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleAdminSDKAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Admin SDK"
    API_ROOT = "https://admin.googleapis.com/admin/directory/v1"


APIService = GoogleAdminSDKAPIService
__all__ = ["GoogleAdminSDKAPIService", "APIService"]
