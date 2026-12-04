"""Offline normalizer for Google's official Discovery Directory and documents."""
from __future__ import annotations
from typing import Any
DISCOVERY_DIRECTORY_URL="https://www.googleapis.com/discovery/v1/apis"
DISCOVERY_GUIDE_URL="https://developers.google.com/discovery/v1/getting_started"
def normalize_discovery_directory(document:dict[str,Any])->list[dict[str,Any]]:
 if not isinstance(document,dict): raise TypeError("DISCOVERY_DOCUMENT_MUST_BE_AN_OBJECT")
 items=document.get("items",[])
 if not isinstance(items,list): raise ValueError("DISCOVERY_ITEMS_MUST_BE_A_LIST")
 rows=[]; seen=set()
 for item in items:
  if not isinstance(item,dict): continue
  api_id,name,version=item.get("id"),item.get("name"),item.get("version")
  if not all(isinstance(v,str) and v.strip() for v in (api_id,name,version)) or api_id in seen: continue
  seen.add(api_id); rows.append({"api_id":api_id,"api_name":name,"version":version,"title":item.get("title"),"description":item.get("description"),"discovery_rest_url":item.get("discoveryRestUrl"),"documentation_url":item.get("documentationLink"),"preferred":item.get("preferred"),"revision":item.get("revision"),"labels":item.get("labels",[]),"source_url":DISCOVERY_DIRECTORY_URL,"evidence_type":"OFFICIAL_DISCOVERY_DIRECTORY_ENTRY","project_enabled":"NOT_ASSESSED","live_connection_verified":False})
 return rows
def normalize_discovery_document(doc:dict[str,Any])->dict[str,Any]:
 if not isinstance(doc,dict): raise TypeError("DISCOVERY_DOCUMENT_MUST_BE_AN_OBJECT")
 name,version=doc.get("name"),doc.get("version")
 if not isinstance(name,str) or not name.strip() or not isinstance(version,str) or not version.strip(): raise ValueError("API_NAME_AND_VERSION_REQUIRED")
 resources=doc.get("resources",{}); schemas=doc.get("schemas",{}); auth=doc.get("auth",{})
 if not all(isinstance(x,dict) for x in (resources,schemas,auth)): raise ValueError("RESOURCES_SCHEMAS_AUTH_MUST_BE_OBJECTS")
 methods=[]
 def walk(tree,prefix=""):
  for key,node in sorted(tree.items()):
   if not isinstance(node,dict): continue
   path=f"{prefix}.{key}" if prefix else key
   for mid,m in sorted((node.get("methods") or {}).items()):
    if isinstance(m,dict): methods.append({"resource_path":path,"method_id":mid,"http_method":m.get("httpMethod"),"path":m.get("path"),"description":m.get("description"),"parameters":m.get("parameters",{}),"request":m.get("request"),"response":m.get("response"),"scopes":m.get("scopes",[])})
   child=node.get("resources",{})
   if isinstance(child,dict): walk(child,path)
 walk(resources)
 oauth=auth.get("oauth2",{}); scopes=oauth.get("scopes",{}) if isinstance(oauth,dict) else {}
 return {"api_name":name,"version":version,"title":doc.get("title"),"description":doc.get("description"),"root_url":doc.get("rootUrl"),"service_path":doc.get("servicePath"),"base_url":doc.get("baseUrl"),"documentation_url":doc.get("documentationLink"),"auth_scopes":[{"scope":k,"description":v.get("description") if isinstance(v,dict) else None} for k,v in sorted(scopes.items())],"methods":methods,"schemas":schemas,"method_count":len(methods),"schema_count":len(schemas),"source_url":doc.get("selfLink") or "CALLER_SUPPLIED_DISCOVERY_DOCUMENT","live_connection_verified":False}
class GoogleOfficialAPICatalogManager:
 PROVIDER="GOOGLE"; LAYER="API"
 def status(self): return {"provider":self.PROVIDER,"layer":self.LAYER,"directory_url":DISCOVERY_DIRECTORY_URL,"guide_url":DISCOVERY_GUIDE_URL,"payload_required":True,"network_fetch_performed":False,"live_connection_verified":False}
 def list_apis(self,payload): return normalize_discovery_directory(payload)
 def inspect_api(self,payload): return normalize_discovery_document(payload)
