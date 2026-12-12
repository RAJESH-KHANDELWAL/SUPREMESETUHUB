"""Google Forms product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleFormsAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Forms"
    API_ROOT = "https://forms.googleapis.com/v1"


APIService = GoogleFormsAPIService
__all__ = ["GoogleFormsAPIService", "APIService"]
