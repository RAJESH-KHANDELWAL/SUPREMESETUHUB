"""DEDICATED VPS hosting API package metadata.

This scaffold does not claim a live provider connection. Add verified provider-specific
routes only after official API documentation, authentication and permissions are reviewed.
"""
PROVIDER_ID = "dedicated_vps"
PROVIDER_NAME = "DEDICATED VPS"
API_INTEGRATION_STATUS = "CATALOG_ONLY"
LIVE_CONNECTION_VERIFIED = False

def provider_metadata():
    return {
        "provider_id": PROVIDER_ID,
        "provider_name": PROVIDER_NAME,
        "integration_status": API_INTEGRATION_STATUS,
        "live_connection_verified": LIVE_CONNECTION_VERIFIED,
    }
