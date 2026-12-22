import json
from pathlib import Path

def test_core_provider_packages():
 root=Path(__file__).resolve().parents[1]
 data=json.loads((root/'provider_registry.json').read_text(encoding='utf-8'))
 assert data['provider_count']==85 and len({p['id'] for p in data['providers']})==85
 for p in data['providers']:
  pkg=root/f"{p['id']}_app_core_ecosystem"
  assert (pkg/'manager.py').is_file() and (pkg/'manager.php').is_file()
  for m in data['module_ids']:
   assert all((pkg/'modules'/m/f).is_file() for f in ('manager.py','manager.php','module.json'))
