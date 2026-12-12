"""Root manager for CLOUD VPS DEDICATED Hosting API ecosystem."""
PROVIDER_ID = "global_cloud_vps_dedicated"
INTEGRATION_STATUS = "STRUCTURE_READY"
LIVE_CONNECTION_VERIFIED = False
def provider_metadata():
    return {"provider_id": PROVIDER_ID, "integration_status": INTEGRATION_STATUS, "live_connection_verified": LIVE_CONNECTION_VERIFIED}
