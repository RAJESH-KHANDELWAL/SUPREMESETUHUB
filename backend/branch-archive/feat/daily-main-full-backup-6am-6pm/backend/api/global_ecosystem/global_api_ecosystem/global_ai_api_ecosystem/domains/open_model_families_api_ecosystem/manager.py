"""Read-only API domain metadata facade: Open Model Families."""
DOMAIN_ID="OPEN_MODEL_FAMILIES"
DOMAIN_NAME="Open Model Families"
DOMAIN_DESCRIPTION="Open-weight model families, checkpoints and distributions."
class DomainManager:
    def status(self): return {"success":True,"layer":"API","domain_id":DOMAIN_ID,"metadata_only":True}
    def get_metadata(self): return {"id":DOMAIN_ID,"name":DOMAIN_NAME,"description":DOMAIN_DESCRIPTION,"layer":"API"}
def get_manager(): return DomainManager()
__all__=["DomainManager","get_manager","DOMAIN_ID"]
