"""Contract tests for hierarchical Agriculture package registries."""
def test_core_registry_contract():
 from ..hierarchical_package_registry import list_subdomain_packages
 items=list_subdomain_packages(); assert len(items)==84
 assert len({(x["domain_id"],x["subdomain_id"]) for x in items})==84

def test_api_registry_contract():
 from ..hierarchical_api_registry import list_api_family_packages
 items=list_api_family_packages(); assert len(items)==83
 assert len({(x["provider_slug"],x["api_family_id"]) for x in items})==83
