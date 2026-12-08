"""Canonical metadata for the Google Gemini ENGINE provider."""
from .models import GoogleGeminiIdentity

IDENTITY = GoogleGeminiIdentity()
PROVIDER = {
    "provider_id": IDENTITY.provider_id,
    "adapter_provider_id": IDENTITY.adapter_provider_id,
    "provider_name": IDENTITY.provider_name,
    "layer": IDENTITY.layer,
    "capabilities": list(IDENTITY.capabilities),
    "integration_status": "NOT_CONFIGURED",
    "live_connection_verified": False,
}
