from backend.core.global_ecosystem.global_core_ecosystem.nvidia_core_ecosystem.manager import get_manager
from backend.core.global_ecosystem.global_core_ecosystem.nvidia_core_ecosystem.product_catalog import list_products
from backend.core.global_ecosystem.global_core_ecosystem.nvidia_core_ecosystem.domain_catalog import list_domains
from backend.core.global_ecosystem.global_core_ecosystem.nvidia_core_ecosystem.master_catalog import reference

def test_products_unique():
    products = list_products()
    assert len(products) == 17
    assert len({item["product_id"] for item in products}) == 17

def test_metadata_only_status():
    manager = get_manager()
    assert manager.status()["status"] == "CORE_CATALOG_ONLY"
    assert manager.health()["live_connections_verified"] == 0

def test_lookup():
    manager = get_manager()
    assert manager.get_product("cuda")["name"] == "CUDA"
    assert manager.get_product("NVIDIA-CUDA-CORE-ECOSYSTEM")["slug"] == "cuda"
    assert manager.get_product("unknown") is None

def test_domains_dependency():
    domains = list_domains()
    assert len(domains) == 22
    assert len({item["domain_id"] for item in domains}) == 22
    assert len(get_manager().dependency_map()["edges"]) == 17

def test_catalog_reference():
    result = reference()
    assert result["target_unique_entries"] == 2468
    assert result["catalog_entries_added"] == 0
    assert result["access_mode"] == "READ_ONLY_ON_DEMAND"
