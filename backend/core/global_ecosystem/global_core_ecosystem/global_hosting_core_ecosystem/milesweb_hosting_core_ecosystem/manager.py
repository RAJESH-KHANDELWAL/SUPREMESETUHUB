"""Root manager for MILESWEB Hosting Core ecosystem."""
PROVIDER_ID = "milesweb"
ECOSYSTEM_STATUS = "STRUCTURE_READY"
def ecosystem_status():
    return {"provider_id": PROVIDER_ID, "status": ECOSYSTEM_STATUS, "live_connection_verified": False}
