"""Google Vertex AI product-specific REST API adapter."""
from __future__ import annotations
from ..transport import GoogleRESTAPIService


class GoogleVertexAIAPIService(GoogleRESTAPIService):
    SERVICE_NAME = "Google Vertex AI"
    API_ROOT = "https://aiplatform.googleapis.com/v1"


APIService = GoogleVertexAIAPIService
__all__ = ["GoogleVertexAIAPIService", "APIService"]
