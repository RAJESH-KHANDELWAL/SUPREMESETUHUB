"""Authentication module manager for NORDICWAY Hosting API."""
MODULE_NAME = "authentication"
PROVIDER_ID = "global_nordicway"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
