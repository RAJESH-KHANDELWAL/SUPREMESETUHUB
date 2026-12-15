"""Adapters module manager for HOSTKEY Hosting API."""
MODULE_NAME = "adapters"
PROVIDER_ID = "hostkey"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
