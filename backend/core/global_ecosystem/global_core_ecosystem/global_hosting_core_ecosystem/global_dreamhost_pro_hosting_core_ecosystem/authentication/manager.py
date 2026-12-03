"""Authentication module manager for DREAMHOST PRO Hosting Core."""
MODULE_NAME = "authentication"
PROVIDER_ID = "global_dreamhost_pro"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
