"""RateLimits module manager for WEBHOSTINGPAD INDIA Hosting API."""
MODULE_NAME = "rate_limits"
PROVIDER_ID = "global_webhostingpad_india"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
