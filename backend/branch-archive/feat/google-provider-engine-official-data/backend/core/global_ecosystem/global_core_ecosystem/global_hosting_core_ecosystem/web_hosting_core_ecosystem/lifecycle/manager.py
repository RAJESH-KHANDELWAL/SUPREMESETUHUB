"""Lifecycle module manager for WEB Hosting Core."""
MODULE_NAME = "lifecycle"
PROVIDER_ID = "web"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
