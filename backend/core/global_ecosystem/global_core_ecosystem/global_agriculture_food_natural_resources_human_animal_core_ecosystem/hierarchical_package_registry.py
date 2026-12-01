"""Hierarchical Agriculture CORE subdomain registry."""
from copy import deepcopy
from importlib import import_module
from .domain_package_catalog import list_domain_packages

def list_subdomain_packages():
 items=[]
 for domain in list_domain_packages():
  mod=import_module(f".{domain['package']}.catalog",__package__)
  for sub in mod.list_subdomains():
   slug=sub["subdomain_id"]; items.append({"domain_id":domain["domain_id"],"subdomain_id":slug,"package":f"{slug}_core_ecosystem","path":f"{domain['package']}/{slug}_core_ecosystem","layer":"GLOBAL_CORE"})
 return deepcopy(items)
def get_subdomain_package(domain_id,subdomain_id): return next((x for x in list_subdomain_packages() if x["domain_id"]==domain_id and x["subdomain_id"]==subdomain_id),None)
