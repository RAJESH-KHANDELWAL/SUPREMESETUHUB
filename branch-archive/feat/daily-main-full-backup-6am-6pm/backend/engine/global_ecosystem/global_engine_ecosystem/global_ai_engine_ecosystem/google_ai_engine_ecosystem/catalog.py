"""Canonical metadata for the Google Gemini ENGINE provider."""
from .models import GoogleGeminiEngineIdentity

IDENTITY = GoogleGeminiEngineIdentity()
PROVIDER = {
    "provider_id": IDENTITY.provider_id,
    "adapter_provider_id": IDENTITY.adapter_provider_id,
    "name": "Google Gemini",
    "layer": IDENTITY.layer,
    "capabilities": list(IDENTITY.capabilities),
    "integration_status": "NOT_CONFIGURED",
    "live_connection_verified": False,
}
