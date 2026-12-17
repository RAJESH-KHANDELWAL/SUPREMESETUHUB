"""Authentication module manager for TENCENT CLOUD Hosting Core."""
MODULE_NAME = "authentication"
PROVIDER_ID = "tencent_cloud"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
