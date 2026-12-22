"""Read-only CORE domain metadata facade: Edge On-Device and Robotics AI."""
DOMAIN_ID="EDGE_ON_DEVICE_AND_ROBOTICS_AI"
DOMAIN_NAME="Edge On-Device and Robotics AI"
DOMAIN_DESCRIPTION="Edge inference, on-device models, robotics and autonomy."
class DomainManager:
    def status(self): return {"success":True,"layer":"CORE","domain_id":DOMAIN_ID,"metadata_only":True}
    def get_metadata(self): return {"id":DOMAIN_ID,"name":DOMAIN_NAME,"description":DOMAIN_DESCRIPTION,"layer":"CORE"}
def get_manager(): return DomainManager()
__all__=["DomainManager","get_manager","DOMAIN_ID"]
