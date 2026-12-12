"""Lifecycle module manager for EDGE CDN Hosting Core."""
MODULE_NAME = "lifecycle"
PROVIDER_ID = "global_edge_cdn"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
