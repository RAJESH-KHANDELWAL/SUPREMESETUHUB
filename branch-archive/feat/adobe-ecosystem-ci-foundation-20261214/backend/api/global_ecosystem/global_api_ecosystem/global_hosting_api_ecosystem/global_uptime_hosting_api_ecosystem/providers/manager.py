"""Providers module manager for UPTIME Hosting API."""
MODULE_NAME = "providers"
PROVIDER_ID = "global_uptime"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
