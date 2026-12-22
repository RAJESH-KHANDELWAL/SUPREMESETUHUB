"""Google Meet product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleMeetAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Meet"
    API_ROOT = "https://meet.googleapis.com/v2"


APIService = GoogleMeetAPIService
__all__ = ["GoogleMeetAPIService", "APIService"]
