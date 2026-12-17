"""Authentication module manager for GANDI Hosting API."""
MODULE_NAME = "authentication"
PROVIDER_ID = "gandi"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
