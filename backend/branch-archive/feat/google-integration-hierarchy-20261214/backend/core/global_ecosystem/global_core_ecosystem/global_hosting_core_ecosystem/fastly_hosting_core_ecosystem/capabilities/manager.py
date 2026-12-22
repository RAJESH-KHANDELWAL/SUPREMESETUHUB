"""Capabilities module manager for FASTLY Hosting Core."""
MODULE_NAME = "capabilities"
PROVIDER_ID = "fastly"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
