"""Authentication module manager for WPX Hosting Core."""
MODULE_NAME = "authentication"
PROVIDER_ID = "wpx"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
