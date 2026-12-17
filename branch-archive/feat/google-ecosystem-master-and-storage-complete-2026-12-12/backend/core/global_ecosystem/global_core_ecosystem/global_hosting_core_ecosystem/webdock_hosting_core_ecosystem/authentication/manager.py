"""Authentication module manager for WEBDOCK Hosting Core."""
MODULE_NAME = "authentication"
PROVIDER_ID = "webdock"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
