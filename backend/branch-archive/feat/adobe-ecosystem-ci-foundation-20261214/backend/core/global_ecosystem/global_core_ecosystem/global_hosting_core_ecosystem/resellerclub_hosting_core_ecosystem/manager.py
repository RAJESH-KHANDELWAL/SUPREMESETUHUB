"""Root manager for RESELLERCLUB Hosting Core ecosystem."""
PROVIDER_ID = "resellerclub"
ECOSYSTEM_STATUS = "STRUCTURE_READY"
def ecosystem_status():
    return {"provider_id": PROVIDER_ID, "status": ECOSYSTEM_STATUS, "live_connection_verified": False}
