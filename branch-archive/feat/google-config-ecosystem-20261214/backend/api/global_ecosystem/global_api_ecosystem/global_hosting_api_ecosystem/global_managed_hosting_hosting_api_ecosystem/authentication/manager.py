"""Authentication module manager for MANAGED HOSTING Hosting API."""
MODULE_NAME = "authentication"
PROVIDER_ID = "global_managed_hosting"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
