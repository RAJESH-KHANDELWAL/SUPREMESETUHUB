"""Services module manager for HOSTPRESTO Hosting Core."""
MODULE_NAME = "services"
PROVIDER_ID = "global_hostpresto"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
