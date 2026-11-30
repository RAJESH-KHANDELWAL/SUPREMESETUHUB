"""Google Business Profile product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleBusinessProfileAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Business Profile"
    API_ROOT = "https://mybusinessbusinessinformation.googleapis.com/v1"


APIService = GoogleBusinessProfileAPIService
__all__ = ["GoogleBusinessProfileAPIService", "APIService"]
