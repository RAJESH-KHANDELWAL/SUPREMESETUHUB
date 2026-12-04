"""Google Docs product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleDocsAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Docs"
    API_ROOT = "https://docs.googleapis.com/v1"


APIService = GoogleDocsAPIService
__all__ = ["GoogleDocsAPIService", "APIService"]
