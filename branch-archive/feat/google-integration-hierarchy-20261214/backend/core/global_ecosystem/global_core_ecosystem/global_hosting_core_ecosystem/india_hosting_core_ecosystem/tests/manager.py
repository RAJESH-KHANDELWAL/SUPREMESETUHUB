"""Tests module manager for INDIA Hosting Core."""
MODULE_NAME = "tests"
PROVIDER_ID = "india"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
