"""Authentication module manager for COMBELL Hosting Core."""
MODULE_NAME = "authentication"
PROVIDER_ID = "combell"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
