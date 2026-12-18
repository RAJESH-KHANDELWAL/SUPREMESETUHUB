"""Capabilities module manager for IDRIVE E2 Hosting Core."""
MODULE_NAME = "capabilities"
PROVIDER_ID = "global_idrive_e2"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
