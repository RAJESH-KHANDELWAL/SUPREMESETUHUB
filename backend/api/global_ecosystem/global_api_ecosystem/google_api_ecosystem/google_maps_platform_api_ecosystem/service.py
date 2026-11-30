"""Google Maps Platform product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleMapsPlatformAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Maps Platform"
    API_ROOT = "https://maps.googleapis.com/maps/api"


APIService = GoogleMapsPlatformAPIService
__all__ = ["GoogleMapsPlatformAPIService", "APIService"]
