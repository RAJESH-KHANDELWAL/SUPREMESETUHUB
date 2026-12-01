"""Contract tests for first-class Agriculture CORE and API packages."""
from pathlib import Path

def test_core_registry_contract():
 from ..hierarchical_package_registry import list_subdomain_packages
 root=Path(__file__).resolve().parents[1]
 items=list_subdomain_packages()
 assert len(items)==84
 assert len({(x["domain_id"],x["subdomain_id"]) for x in items})==84
 for item in items:
  package=root/item["path"]
  assert (package/"README.md").is_file()
  assert (package/"manager.py").is_file()
  assert (package/"manager.php").is_file()
  assert (package/"__init__.py").is_file()

def test_api_registry_contract():
 from ..hierarchical_api_registry import list_api_family_packages
 root=Path(__file__).resolve().parents[1]
 items=list_api_family_packages()
 assert len(items)==83
 assert len({(x["provider_slug"],x["api_family_id"]) for x in items})==83
 for item in items:
  package=root/item["path"]
  assert (package/"README.md").is_file()
  assert (package/"manager.py").is_file()
  assert (package/"manager.php").is_file()
  assert (package/"service.py").is_file()
  assert (package/"__init__.py").is_file()
