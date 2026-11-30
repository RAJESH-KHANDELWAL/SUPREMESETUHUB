"""Metadata-only API registry entry for AWS Systems Manager for SAP; official API coverage is unverified."""
SERVICE_NAME = "AWS Systems Manager for SAP"
SERVICE_SLUG = "ssm_sap"

def get_metadata():
    return {"provider":"aws","name":SERVICE_NAME,"slug":SERVICE_SLUG,"official_api_verified":False,"api_available":None,"live_connection_verified":False,"network_requests_enabled":False,"status":"OFFICIAL_API_REFERENCE_NOT_YET_RECONCILED"}

class AwsApiServiceManager:
    def status(self): return get_metadata()

def get_manager(): return AwsApiServiceManager()
