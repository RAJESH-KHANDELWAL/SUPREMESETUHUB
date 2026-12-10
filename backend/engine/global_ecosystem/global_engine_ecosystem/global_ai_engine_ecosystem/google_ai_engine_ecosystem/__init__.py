"""Independent Google Gemini ENGINE provider boundary."""
LAYER = "ENGINE"
PROVIDER_ID = "google"
PROVIDER_NAME = "Google Gemini"
ADAPTER_PROVIDER_ID = "google_gemini"
INTEGRATION_STATUS = "NOT_CONFIGURED"
LIVE_CONNECTION_VERIFIED = False

from .engine import ProviderEngine

__all__ = [
    "LAYER", "PROVIDER_ID", "PROVIDER_NAME", "ADAPTER_PROVIDER_ID",
    "INTEGRATION_STATUS", "LIVE_CONNECTION_VERIFIED", "ProviderEngine",
]
