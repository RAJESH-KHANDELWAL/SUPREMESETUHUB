"""Capabilities module manager for GOOGLE CLOUD Hosting Core."""
MODULE_NAME = "capabilities"
PROVIDER_ID = "google_cloud"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
