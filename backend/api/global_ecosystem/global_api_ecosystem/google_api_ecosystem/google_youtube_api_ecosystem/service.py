"""YouTube Data product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleYouTubeAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "YouTube Data"
    API_ROOT = "https://youtube.googleapis.com/youtube/v3"


APIService = GoogleYouTubeAPIService
__all__ = ["GoogleYouTubeAPIService", "APIService"]
