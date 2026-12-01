"""DeepSeek Core manager with official inventory discovery."""
from __future__ import annotations
from typing import Any
from .catalog import get_catalog, list_capabilities
from .orchestrator import DeepSeekCoreOrchestrator
from .policy import public_provider_metadata
from .deepseek_official_catalog import get_catalog as get_official_catalog
class DeepSeekCoreManager:
 NAME="DEEPSEEK CORE ECOSYSTEM"; ECOSYSTEM_ID="DEEPSEEK-CORE-ECOSYSTEM"
 def __init__(self)->None: self._orchestrator=DeepSeekCoreOrchestrator()
 def status(self)->dict[str,Any]:
  c=public_provider_metadata(get_catalog()); return {"success":True,"ecosystem_id":self.ECOSYSTEM_ID,"name":self.NAME,"provider":"deepseek","status":c["status"],"capability_count":len(c["capabilities"]),"live_connection_verified":False,"api_calls_performed":0,"health":self._orchestrator.health()}
 def health(self): return self._orchestrator.health()
 def list_capabilities(self): return self._orchestrator.capabilities()
 def get_capability(self,capability:str): return list_capabilities().get(capability.strip().casefold()) if isinstance(capability,str) else None
 def validate(self,capability:str,payload:dict[str,Any]): return self._orchestrator.validate(capability,payload)
 def dependency_map(self): return self._orchestrator.dependency_map()
 def list_official_catalog(self): return get_official_catalog()
def get_manager()->DeepSeekCoreManager: return DeepSeekCoreManager()
__all__=["DeepSeekCoreManager","get_manager"]
