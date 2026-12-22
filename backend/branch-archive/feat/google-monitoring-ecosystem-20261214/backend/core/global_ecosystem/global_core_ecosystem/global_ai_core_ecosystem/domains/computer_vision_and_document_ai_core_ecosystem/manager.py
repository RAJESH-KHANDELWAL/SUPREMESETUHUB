"""Read-only CORE domain metadata facade: Computer Vision and Document AI."""
DOMAIN_ID="COMPUTER_VISION_AND_DOCUMENT_AI"
DOMAIN_NAME="Computer Vision and Document AI"
DOMAIN_DESCRIPTION="Vision, OCR, document intelligence and extraction."
class DomainManager:
    def status(self): return {"success":True,"layer":"CORE","domain_id":DOMAIN_ID,"metadata_only":True}
    def get_metadata(self): return {"id":DOMAIN_ID,"name":DOMAIN_NAME,"description":DOMAIN_DESCRIPTION,"layer":"CORE"}
def get_manager(): return DomainManager()
__all__=["DomainManager","get_manager","DOMAIN_ID"]
