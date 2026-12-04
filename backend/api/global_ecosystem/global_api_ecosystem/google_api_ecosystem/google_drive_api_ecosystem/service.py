"""Google Drive product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleDriveAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Drive"
    API_ROOT = "https://www.googleapis.com/drive/v3"


APIService = GoogleDriveAPIService
__all__ = ["GoogleDriveAPIService", "APIService"]
