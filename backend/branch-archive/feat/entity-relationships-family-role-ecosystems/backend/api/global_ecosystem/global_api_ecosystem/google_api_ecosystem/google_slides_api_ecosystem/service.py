"""Google Slides product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleSlidesAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Slides"
    API_ROOT = "https://slides.googleapis.com/v1"


APIService = GoogleSlidesAPIService
__all__ = ["GoogleSlidesAPIService", "APIService"]
