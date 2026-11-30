"""AWS VPC Networking API family manager; metadata only."""
class AwsVpcNetworkingApiManager:
    FAMILY_ID="vpc_networking"; PACKAGE="aws_vpc_networking_api_ecosystem"
    def status(self): return {"success":True,"provider":"aws","family_id":self.FAMILY_ID,"package":self.PACKAGE,"status":"API_CATALOG_ONLY","connected":False,"live_connection_verified":False,"network_requests_enabled":False}
def get_manager(): return AwsVpcNetworkingApiManager()
__all__=["AwsVpcNetworkingApiManager","get_manager"]
