"""Authentication module manager for SUPABASE Hosting API."""
MODULE_NAME = "authentication"
PROVIDER_ID = "supabase"
MODULE_STATUS = "STRUCTURE_READY"
def module_metadata():
    return {"module": MODULE_NAME, "provider_id": PROVIDER_ID, "status": MODULE_STATUS}
