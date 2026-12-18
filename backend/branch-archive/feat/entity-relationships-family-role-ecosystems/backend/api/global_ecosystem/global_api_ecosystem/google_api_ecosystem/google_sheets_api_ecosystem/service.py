"""Google Sheets product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleSheetsAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Sheets"
    API_ROOT = "https://sheets.googleapis.com/v4"


APIService = GoogleSheetsAPIService
__all__ = ["GoogleSheetsAPIService", "APIService"]
