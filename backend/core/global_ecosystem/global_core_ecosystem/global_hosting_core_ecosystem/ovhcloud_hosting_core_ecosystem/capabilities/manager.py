"""Capabilities module manager for OVHCLOUD Hosting Core."""
MODULE_NAME = "capabilities"
PROVIDER_ID = "ovhcloud"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
