"""Authentication module manager for INTERNETVIKINGS Hosting API."""
MODULE_NAME = "authentication"
PROVIDER_ID = "global_internetvikings"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
