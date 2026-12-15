"""RateLimits module manager for STRATO Hosting API."""
MODULE_NAME = "rate_limits"
PROVIDER_ID = "strato"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
