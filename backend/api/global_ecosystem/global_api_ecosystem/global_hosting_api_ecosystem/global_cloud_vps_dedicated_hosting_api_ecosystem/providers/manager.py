"""Providers module manager for CLOUD VPS DEDICATED Hosting API."""
MODULE_NAME = "providers"
PROVIDER_ID = "global_cloud_vps_dedicated"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
