"""Lifecycle module manager for MAILGUN Hosting Core."""
MODULE_NAME = "lifecycle"
PROVIDER_ID = "global_mailgun"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
