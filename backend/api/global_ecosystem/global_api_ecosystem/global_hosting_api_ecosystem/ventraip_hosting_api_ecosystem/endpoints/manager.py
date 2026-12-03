"""Endpoints module manager for VENTRAIP Hosting API."""
MODULE_NAME = "endpoints"
PROVIDER_ID = "ventraip"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
