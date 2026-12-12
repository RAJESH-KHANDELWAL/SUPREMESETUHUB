"""AWS lightsail API-family manager; metadata only."""
class AwsLightsailApiManager:
    FAMILY_ID="lightsail"; PACKAGE="aws_lightsail_api_ecosystem"
    def status(self): return {"success":True,"provider":"aws","family_id":self.FAMILY_ID,"package":self.PACKAGE,"status":"API_CATALOG_ONLY","connected":False,"live_connection_verified":False,"network_requests_enabled":False}
def get_manager(): return AwsLightsailApiManager()
__all__=["AwsLightsailApiManager","get_manager"]
