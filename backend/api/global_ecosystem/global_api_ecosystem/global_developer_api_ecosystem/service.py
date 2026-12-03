"""Read-only canonical developer API provider registry service."""
import json
from pathlib import Path
_REGISTRY=Path(__file__).with_name('official_api_registry.json')
def get_developer_api_registry() -> dict: return json.loads(_REGISTRY.read_text(encoding='utf-8'))
def list_developer_api_providers() -> list[dict]: return list(get_developer_api_registry()['providers'])
def developer_api_inventory_summary() -> dict:
    data=get_developer_api_registry()
    return {'provider_reference_count':data['provider_reference_count'],'documentation_reference_count':data['documentation_reference_count'],'live_integrations_verified':0,'credentials_configured':0,'network_calls_enabled':False}
