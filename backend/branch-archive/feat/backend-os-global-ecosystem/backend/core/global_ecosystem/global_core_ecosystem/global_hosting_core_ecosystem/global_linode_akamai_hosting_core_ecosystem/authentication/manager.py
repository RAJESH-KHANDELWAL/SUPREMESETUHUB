"""Authentication module manager for LINODE AKAMAI Hosting Core."""
MODULE_NAME = "authentication"
PROVIDER_ID = "global_linode_akamai"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
