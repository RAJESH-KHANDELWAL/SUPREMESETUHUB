"""Lifecycle module manager for HEROKU Hosting Core."""
MODULE_NAME = "lifecycle"
PROVIDER_ID = "heroku"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
