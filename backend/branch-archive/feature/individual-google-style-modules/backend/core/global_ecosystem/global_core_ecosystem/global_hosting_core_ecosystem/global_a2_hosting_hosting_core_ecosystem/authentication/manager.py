"""Authentication module manager for A2 HOSTING Hosting Core."""
MODULE_NAME = "authentication"
PROVIDER_ID = "global_a2_hosting"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
