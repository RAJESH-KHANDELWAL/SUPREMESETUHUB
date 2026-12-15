"""Providers module manager for WASABI Hosting API."""
MODULE_NAME = "providers"
PROVIDER_ID = "wasabi"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
