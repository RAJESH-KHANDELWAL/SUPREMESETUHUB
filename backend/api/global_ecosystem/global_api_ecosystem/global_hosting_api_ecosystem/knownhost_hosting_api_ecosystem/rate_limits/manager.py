"""RateLimits module manager for KNOWNHOST Hosting API."""
MODULE_NAME = "rate_limits"
PROVIDER_ID = "knownhost"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
