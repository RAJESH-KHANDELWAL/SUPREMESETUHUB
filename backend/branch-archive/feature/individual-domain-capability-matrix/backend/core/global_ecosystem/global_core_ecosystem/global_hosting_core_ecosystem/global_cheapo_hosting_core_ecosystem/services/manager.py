"""Services module manager for CHEAPO Hosting Core."""
MODULE_NAME = "services"
PROVIDER_ID = "global_cheapo"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
