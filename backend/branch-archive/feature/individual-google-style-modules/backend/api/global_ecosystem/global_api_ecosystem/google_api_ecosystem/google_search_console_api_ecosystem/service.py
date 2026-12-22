"""Google Search Console product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleSearchConsoleAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Search Console"
    API_ROOT = "https://searchconsole.googleapis.com/webmasters/v3"


APIService = GoogleSearchConsoleAPIService
__all__ = ["GoogleSearchConsoleAPIService", "APIService"]
