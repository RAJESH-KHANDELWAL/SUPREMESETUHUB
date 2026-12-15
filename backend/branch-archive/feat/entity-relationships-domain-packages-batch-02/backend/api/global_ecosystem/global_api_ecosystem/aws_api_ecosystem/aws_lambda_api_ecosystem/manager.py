"""AWS lambda API-family manager; metadata only."""
class AwsLambdaApiManager:
    FAMILY_ID="lambda"; PACKAGE="aws_lambda_api_ecosystem"
    def status(self): return {"success":True,"provider":"aws","family_id":self.FAMILY_ID,"package":self.PACKAGE,"status":"API_CATALOG_ONLY","connected":False,"live_connection_verified":False,"network_requests_enabled":False}
def get_manager(): return AwsLambdaApiManager()
__all__=["AwsLambdaApiManager","get_manager"]
