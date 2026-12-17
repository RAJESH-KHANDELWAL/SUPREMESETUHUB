"""Root manager for FASTCOMET Hosting Core ecosystem."""
PROVIDER_ID = "fastcomet"
ECOSYSTEM_STATUS = "STRUCTURE_READY"
def ecosystem_status():
    return {"provider_id": PROVIDER_ID, "status": ECOSYSTEM_STATUS, "live_connection_verified": False}
