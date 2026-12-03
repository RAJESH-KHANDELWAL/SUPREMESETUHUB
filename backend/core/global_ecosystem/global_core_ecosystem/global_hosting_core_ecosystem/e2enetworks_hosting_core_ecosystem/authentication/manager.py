"""Authentication module manager for E2ENETWORKS Hosting Core."""
MODULE_NAME = "authentication"
PROVIDER_ID = "e2enetworks"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
