"""Read-only CORE domain metadata facade: Search RAG and Knowledge Retrieval."""
DOMAIN_ID="SEARCH_RAG_AND_KNOWLEDGE_RETRIEVAL"
DOMAIN_NAME="Search RAG and Knowledge Retrieval"
DOMAIN_DESCRIPTION="Search, retrieval and knowledge discovery."
class DomainManager:
    def status(self): return {"success":True,"layer":"CORE","domain_id":DOMAIN_ID,"metadata_only":True}
    def get_metadata(self): return {"id":DOMAIN_ID,"name":DOMAIN_NAME,"description":DOMAIN_DESCRIPTION,"layer":"CORE"}
def get_manager(): return DomainManager()
__all__=["DomainManager","get_manager","DOMAIN_ID"]
