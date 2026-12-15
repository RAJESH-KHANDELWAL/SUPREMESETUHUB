"""Authentication module manager for EQUINIX Hosting Core."""
MODULE_NAME = "authentication"
PROVIDER_ID = "equinix"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
