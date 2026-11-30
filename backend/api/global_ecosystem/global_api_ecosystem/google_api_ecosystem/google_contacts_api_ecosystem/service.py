"""Google Contacts product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleContactsAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Contacts"
    API_ROOT = "https://people.googleapis.com/v1"


APIService = GoogleContactsAPIService
__all__ = ["GoogleContactsAPIService", "APIService"]
