"""Authentication module manager for GOOGLE APP ENGINE Hosting Core."""
MODULE_NAME = "authentication"
PROVIDER_ID = "global_google_app_engine"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
