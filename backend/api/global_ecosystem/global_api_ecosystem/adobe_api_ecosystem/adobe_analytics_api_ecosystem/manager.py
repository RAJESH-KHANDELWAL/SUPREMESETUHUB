"""Adobe Analytics API 2.0 contract manager; no network requests are made."""
import json
from pathlib import Path

class AdobeAnalyticsApiManager:
    def get_metadata(self):
        contract=json.loads((Path(__file__).parent/"api_contract.json").read_text(encoding="utf-8"))
        if contract.get("provider")!="adobe" or contract.get("api_version")!="2.0":
            raise ValueError("ADOBE_ANALYTICS_CONTRACT_INVALID")
        endpoints=contract.get("endpoint_catalog",[])
        if not isinstance(endpoints,list): raise ValueError("ADOBE_ENDPOINT_CATALOG_MUST_BE_A_LIST")
        if contract.get("endpoint_catalog_count")!=len(endpoints): raise ValueError("ADOBE_ANALYTICS_ENDPOINT_COUNT_MISMATCH")
        return {**contract,"authentication_configured":False,"api_calls_performed":0}
    def status(self): return {"success":True,**self.get_metadata()}
    def is_implementable(self):
        m=self.get_metadata()
        return bool(m.get("entitlement_verified")) and bool(m.get("endpoint_catalog"))

def get_manager(): return AdobeAnalyticsApiManager()
__all__=["AdobeAnalyticsApiManager","get_manager"]
