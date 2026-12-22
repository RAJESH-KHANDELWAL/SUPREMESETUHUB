"""Google Ads product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleAdsAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Ads"
    API_ROOT = "https://googleads.googleapis.com"


APIService = GoogleAdsAPIService
__all__ = ["GoogleAdsAPIService", "APIService"]
