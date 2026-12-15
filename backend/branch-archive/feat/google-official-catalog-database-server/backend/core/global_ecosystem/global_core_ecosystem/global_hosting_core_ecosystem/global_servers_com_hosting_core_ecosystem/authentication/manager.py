"""Authentication module manager for SERVERS COM Hosting Core."""
MODULE_NAME = "authentication"
PROVIDER_ID = "global_servers_com"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
