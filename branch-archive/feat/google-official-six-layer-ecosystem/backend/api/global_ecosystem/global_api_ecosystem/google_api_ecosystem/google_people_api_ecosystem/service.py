"""Google People product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GooglePeopleAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google People"
    API_ROOT = "https://people.googleapis.com/v1"


APIService = GooglePeopleAPIService
__all__ = ["GooglePeopleAPIService", "APIService"]
