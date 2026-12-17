"""Clients module manager for CRAZYDOMAINS Hosting API."""
MODULE_NAME = "clients"
PROVIDER_ID = "crazydomains"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
