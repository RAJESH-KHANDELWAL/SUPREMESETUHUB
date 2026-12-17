"""RateLimits module manager for EDGE CDN Hosting API."""
MODULE_NAME = "rate_limits"
PROVIDER_ID = "global_edge_cdn"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
