"""Root manager for MANAGED DATABASE Hosting Core ecosystem."""
PROVIDER_ID = "global_managed_database"
ECOSYSTEM_STATUS = "STRUCTURE_READY"
def ecosystem_status():
    return {"provider_id": PROVIDER_ID, "status": ECOSYSTEM_STATUS, "live_connection_verified": False}
