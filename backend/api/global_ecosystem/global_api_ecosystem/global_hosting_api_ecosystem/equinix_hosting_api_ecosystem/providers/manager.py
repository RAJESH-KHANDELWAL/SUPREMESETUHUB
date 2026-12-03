"""Providers module manager for EQUINIX Hosting API."""
MODULE_NAME = "providers"
PROVIDER_ID = "equinix"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
