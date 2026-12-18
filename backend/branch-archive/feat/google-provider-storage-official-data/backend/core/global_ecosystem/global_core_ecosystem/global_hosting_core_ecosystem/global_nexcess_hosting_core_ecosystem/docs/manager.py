"""Docs module manager for NEXCESS Hosting Core."""
MODULE_NAME = "docs"
PROVIDER_ID = "global_nexcess"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
