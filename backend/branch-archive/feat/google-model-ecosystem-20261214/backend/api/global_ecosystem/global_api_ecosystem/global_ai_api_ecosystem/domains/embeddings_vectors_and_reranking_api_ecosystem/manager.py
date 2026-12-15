"""Read-only API domain metadata facade: Embeddings Vectors and Reranking."""
DOMAIN_ID="EMBEDDINGS_VECTORS_AND_RERANKING"
DOMAIN_NAME="Embeddings Vectors and Reranking"
DOMAIN_DESCRIPTION="Embeddings, vector search and semantic ranking."
class DomainManager:
    def status(self): return {"success":True,"layer":"API","domain_id":DOMAIN_ID,"metadata_only":True}
    def get_metadata(self): return {"id":DOMAIN_ID,"name":DOMAIN_NAME,"description":DOMAIN_DESCRIPTION,"layer":"API"}
def get_manager(): return DomainManager()
__all__=["DomainManager","get_manager","DOMAIN_ID"]
