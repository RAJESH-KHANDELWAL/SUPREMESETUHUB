"""Google Cloud Resource Manager product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleCloudAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Cloud Resource Manager"
    API_ROOT = "https://cloudresourcemanager.googleapis.com/v3"


APIService = GoogleCloudAPIService
__all__ = ["GoogleCloudAPIService", "APIService"]
