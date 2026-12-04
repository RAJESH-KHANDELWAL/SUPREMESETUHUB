"""Root manager for HOSTING CO UK Hosting Core ecosystem."""
PROVIDER_ID = "global_hosting_co_uk"
ECOSYSTEM_STATUS = "STRUCTURE_READY"
def ecosystem_status():
    return {"provider_id": PROVIDER_ID, "status": ECOSYSTEM_STATUS, "live_connection_verified": False}
