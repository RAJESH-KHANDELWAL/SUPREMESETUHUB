"""Google Analytics Data product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleAnalyticsAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Analytics Data"
    API_ROOT = "https://analyticsdata.googleapis.com/v1beta"


APIService = GoogleAnalyticsAPIService
__all__ = ["GoogleAnalyticsAPIService", "APIService"]
