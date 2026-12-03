"""Docs module manager for DIGITALOCEAN SPACES Hosting Core."""
MODULE_NAME = "docs"
PROVIDER_ID = "global_digitalocean_spaces"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
