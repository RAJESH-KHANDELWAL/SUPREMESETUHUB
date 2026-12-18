"""Authentication module manager for EDGE STORAGE CDN Hosting Core."""
MODULE_NAME = "authentication"
PROVIDER_ID = "edge_storage_cdn"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
