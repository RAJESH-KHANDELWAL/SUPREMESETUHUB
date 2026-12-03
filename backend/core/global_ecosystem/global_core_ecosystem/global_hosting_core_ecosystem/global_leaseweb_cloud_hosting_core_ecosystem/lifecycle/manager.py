"""Lifecycle module manager for LEASEWEB CLOUD Hosting Core."""
MODULE_NAME = "lifecycle"
PROVIDER_ID = "global_leaseweb_cloud"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
