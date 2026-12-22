"""Endpoints module manager for WORDPRESS COM Hosting API."""
MODULE_NAME = "endpoints"
PROVIDER_ID = "wordpress_com"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
