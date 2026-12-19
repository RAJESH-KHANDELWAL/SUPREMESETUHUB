"""Adobe family manager reading its official API contract."""
import json
from pathlib import Path

class AdobeProductApiManager:
    def get_metadata(self):
        contract=json.loads((Path(__file__).parent/"api_contract.json").read_text(encoding="utf-8"))
        if contract.get("provider")!="adobe": raise ValueError("ADOBE_API_CONTRACT_PROVIDER_MISMATCH")
        endpoints=contract.get("endpoint_catalog",[])
        if not isinstance(endpoints,list): raise ValueError("ADOBE_ENDPOINT_CATALOG_MUST_BE_A_LIST")
        return {**contract,"endpoint_catalog_count":len(endpoints),"authentication_configured":False,"api_calls_performed":0}
    def status(self): return {"success":True,**self.get_metadata()}
    def is_implementable(self):
        m=self.get_metadata()
        return bool(m.get("entitlement_verified")) and bool(m.get("endpoint_catalog"))

def get_manager(): return AdobeProductApiManager()
__all__=["AdobeProductApiManager","get_manager"]
