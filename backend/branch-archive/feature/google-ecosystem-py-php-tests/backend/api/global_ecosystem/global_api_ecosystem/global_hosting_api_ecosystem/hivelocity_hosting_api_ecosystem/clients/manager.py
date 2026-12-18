"""Clients module manager for HIVELOCITY Hosting API."""
MODULE_NAME = "clients"
PROVIDER_ID = "hivelocity"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
