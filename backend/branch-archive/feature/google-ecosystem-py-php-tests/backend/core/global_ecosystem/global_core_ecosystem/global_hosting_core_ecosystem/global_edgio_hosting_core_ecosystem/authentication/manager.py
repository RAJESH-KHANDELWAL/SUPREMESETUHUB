"""Authentication module manager for EDGIO Hosting Core."""
MODULE_NAME = "authentication"
PROVIDER_ID = "global_edgio"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
