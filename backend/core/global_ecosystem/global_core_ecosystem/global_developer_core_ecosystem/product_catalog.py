"""Developer provider inventory facade; preserves the domain catalog API."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any
from .catalog import get_global_developer_core_catalog
_REGISTRY=Path(__file__).with_name('provider_directory_registry.json')
def list_developer_modules() -> list[dict[str,Any]]: return get_global_developer_core_catalog()['children']
def list_developer_providers() -> list[dict[str,Any]]: return list(json.loads(_REGISTRY.read_text(encoding='utf-8'))['providers'])
def developer_inventory_summary() -> dict[str,Any]:
    items=list_developer_modules(); providers=list_developer_providers()
    return {'module_count':len(items),'provider_module_count':sum(x['ecosystem_type']=='PROVIDER_CORE_SERVICE' for x in items),'domain_module_count':sum(x['ecosystem_type']=='DEVELOPER_DOMAIN_CORE' for x in items),'canonical_provider_count':len(providers),'category_count':len({p['category'] for p in providers}),'live_connections_verified':0}
