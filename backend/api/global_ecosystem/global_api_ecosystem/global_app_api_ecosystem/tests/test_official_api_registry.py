import json
from pathlib import Path

def test_api_registry_is_conservative():
 root=Path(__file__).resolve().parents[1]
 data=json.loads((root/'official_api_registry.json').read_text(encoding='utf-8'))
 assert data['provider_count']==85 and len({p['id'] for p in data['providers']})==85
 assert all(p['integration_status']=='NOT_CONFIGURED' and p['live_connection_verified'] is False for p in data['providers'])
 assert all(bool(p['official_documentation_url']) == (p['api_documentation_status']=='OFFICIAL_DOCUMENTATION_REFERENCE_RECORDED') for p in data['providers'])
