"""Google Chat product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleChatAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Chat"
    API_ROOT = "https://chat.googleapis.com/v1"


APIService = GoogleChatAPIService
__all__ = ["GoogleChatAPIService", "APIService"]
