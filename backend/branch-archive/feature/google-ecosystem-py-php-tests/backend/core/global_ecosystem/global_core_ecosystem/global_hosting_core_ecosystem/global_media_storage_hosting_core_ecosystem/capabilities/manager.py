"""Capabilities module manager for MEDIA STORAGE Hosting Core."""
MODULE_NAME = "capabilities"
PROVIDER_ID = "global_media_storage"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
