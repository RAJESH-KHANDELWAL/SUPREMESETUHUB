"""Adobe API provider manager backed by all eight family contracts."""
import json
from pathlib import Path
FAMILIES=("adobe_acrobat_sign_api_ecosystem","adobe_commerce_api_ecosystem","adobe_creative_cloud_assets_api_ecosystem","adobe_experience_platform_api_ecosystem","adobe_firefly_services_api_ecosystem","adobe_oauth_identity_ecosystem","adobe_pdf_services_api_ecosystem","adobe_video_frameio_api_ecosystem")
class AdobeAPIManager:
    def list_families(self):
        result=[]
        for name in FAMILIES:
            data=json.loads((Path(__file__).parent/name/"api_contract.json").read_text(encoding="utf-8"))
            if data.get("provider")!="adobe": raise ValueError("ADOBE_API_CONTRACT_PROVIDER_MISMATCH")
            data["folder"]=name
            data["endpoint_catalog_count"]=len(data.get("endpoint_catalog",[]))
            data["authentication_configured"]=False
            data["api_calls_performed"]=0
            result.append(data)
        return result
    def status(self):
        items=self.list_families()
        return {"success":True,"provider":"Adobe","layer":"API","family_count":len(items),
        "official_references_recorded":sum(bool(x.get("official_documentation_url")) for x in items),
        "account_entitlements_verified":sum(bool(x.get("entitlement_verified")) for x in items),
        "endpoint_catalogs_populated":sum(bool(x.get("endpoint_catalog")) for x in items),
        "authentication_configured":False,"live_api_connections_verified":sum(bool(x.get("live_connection_verified")) for x in items),
        "api_calls_performed":0,"data_policy":"ADOBE_OFFICIAL_PUBLIC_DOCUMENTATION_ONLY","families":items}
def get_manager(): return AdobeAPIManager()
__all__=["AdobeAPIManager","FAMILIES","get_manager"]
