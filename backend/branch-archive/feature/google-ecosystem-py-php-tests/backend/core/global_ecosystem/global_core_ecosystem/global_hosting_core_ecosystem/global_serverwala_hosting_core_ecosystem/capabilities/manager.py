"""Capabilities module manager for SERVERWALA Hosting Core."""
MODULE_NAME = "capabilities"
PROVIDER_ID = "global_serverwala"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
