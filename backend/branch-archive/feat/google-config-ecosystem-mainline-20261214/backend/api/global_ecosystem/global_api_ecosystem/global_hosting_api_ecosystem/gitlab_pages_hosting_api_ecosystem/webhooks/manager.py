"""Webhooks module manager for GITLAB PAGES Hosting API."""
MODULE_NAME = "webhooks"
PROVIDER_ID = "gitlab_pages"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
