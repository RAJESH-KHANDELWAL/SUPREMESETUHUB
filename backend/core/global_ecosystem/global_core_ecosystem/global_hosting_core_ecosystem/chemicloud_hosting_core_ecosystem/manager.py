"""Root manager for CHEMICLOUD Hosting Core ecosystem."""
PROVIDER_ID = "chemicloud"
ECOSYSTEM_STATUS = "STRUCTURE_READY"
def ecosystem_status():
    return {"provider_id": PROVIDER_ID, "status": ECOSYSTEM_STATUS, "live_connection_verified": False}
