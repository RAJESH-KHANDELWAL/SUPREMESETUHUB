"""Authentication module manager for INTERSERVER Hosting API."""
MODULE_NAME = "authentication"
PROVIDER_ID = "interserver"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
