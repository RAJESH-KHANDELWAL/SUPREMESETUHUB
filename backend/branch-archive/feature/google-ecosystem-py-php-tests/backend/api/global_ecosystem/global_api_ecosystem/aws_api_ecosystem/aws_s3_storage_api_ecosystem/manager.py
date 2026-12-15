"""AWS s3_storage API-family manager; metadata only."""
class AwsS3StorageApiManager:
    FAMILY_ID="s3_storage"; PACKAGE="aws_s3_storage_api_ecosystem"
    def status(self): return {"success":True,"provider":"aws","family_id":self.FAMILY_ID,"package":self.PACKAGE,"status":"API_CATALOG_ONLY","connected":False,"live_connection_verified":False,"network_requests_enabled":False}
def get_manager(): return AwsS3StorageApiManager()
__all__=["AwsS3StorageApiManager","get_manager"]
