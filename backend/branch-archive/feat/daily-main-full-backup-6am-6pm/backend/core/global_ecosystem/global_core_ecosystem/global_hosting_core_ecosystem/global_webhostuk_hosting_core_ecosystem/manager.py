"""Root manager for WEBHOSTUK Hosting Core ecosystem."""
PROVIDER_ID = "global_webhostuk"
ECOSYSTEM_STATUS = "STRUCTURE_READY"
def ecosystem_status():
    return {"provider_id": PROVIDER_ID, "status": ECOSYSTEM_STATUS, "live_connection_verified": False}
