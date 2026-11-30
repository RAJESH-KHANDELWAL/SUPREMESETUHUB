"""Firebase Management product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleFirebaseAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Firebase Management"
    API_ROOT = "https://firebase.googleapis.com/v1beta1"


APIService = GoogleFirebaseAPIService
__all__ = ["GoogleFirebaseAPIService", "APIService"]
