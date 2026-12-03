"""Public service entry point for Google Gemini API."""
from .google_gemini_api_ecosystem import GeminiConfigurationError, GoogleGeminiAPIService


class APIService(GoogleGeminiAPIService):
    """SDK-backed Gemini adapter; credentials are supplied at call time."""
    API_ROOT = "https://generativelanguage.googleapis.com/v1beta"


__all__ = ["APIService", "GeminiConfigurationError", "GoogleGeminiAPIService"]
