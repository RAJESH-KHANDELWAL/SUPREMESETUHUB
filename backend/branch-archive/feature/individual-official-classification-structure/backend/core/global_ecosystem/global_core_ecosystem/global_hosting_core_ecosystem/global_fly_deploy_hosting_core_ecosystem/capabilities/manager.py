"""Capabilities module manager for FLY DEPLOY Hosting Core."""
MODULE_NAME = "capabilities"
PROVIDER_ID = "global_fly_deploy"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
