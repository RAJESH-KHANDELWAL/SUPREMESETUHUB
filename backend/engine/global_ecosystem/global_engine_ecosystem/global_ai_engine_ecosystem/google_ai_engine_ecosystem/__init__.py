"""Independent Google Gemini provider execution boundary."""
from .engine import GoogleGeminiEngine
from .manager import GoogleGeminiEngineManager, get_manager

LAYER = "ENGINE"
PROVIDER_ID = "google"
ADAPTER_PROVIDER_ID = "google_gemini"
PROVIDER_NAME = "Google Gemini"

__all__ = [
    "LAYER",
    "PROVIDER_ID",
    "ADAPTER_PROVIDER_ID",
    "PROVIDER_NAME",
    "GoogleGeminiEngine",
    "GoogleGeminiEngineManager",
    "get_manager",
]
