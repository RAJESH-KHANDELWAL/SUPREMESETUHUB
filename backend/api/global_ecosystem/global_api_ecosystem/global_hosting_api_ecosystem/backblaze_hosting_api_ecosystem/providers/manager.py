"""Providers module manager for BACKBLAZE Hosting API."""
MODULE_NAME = "providers"
PROVIDER_ID = "backblaze"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
