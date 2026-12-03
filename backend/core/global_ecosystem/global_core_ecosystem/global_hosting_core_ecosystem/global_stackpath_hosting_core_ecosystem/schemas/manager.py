"""Schemas module manager for STACKPATH Hosting Core."""
MODULE_NAME = "schemas"
PROVIDER_ID = "global_stackpath"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
