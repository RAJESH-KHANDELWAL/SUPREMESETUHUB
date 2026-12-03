from ..institution_standards_catalog import INSTITUTIONS, STANDARDS, list_institutions, list_standards, get_institution, get_register_summary
from ..domain_catalog import list_domains
from ..manager import get_manager

def test_official_registers_are_unique_and_source_linked():
    assert len(INSTITUTIONS) >= 25
    assert len({x["slug"] for x in INSTITUTIONS}) == len(INSTITUTIONS)
    assert all(x["url"].startswith("https://") for x in INSTITUTIONS)
    assert len({x["slug"] for x in STANDARDS}) == len(STANDARDS)
    assert all(x["url"].startswith("https://") for x in STANDARDS)

def test_register_domain_crosswalks_use_stable_core_ids():
    valid = {x["domain_id"] for x in list_domains()}
    for item in list_institutions() + list_standards():
        assert item["domains"] and set(item["domains"]).issubset(valid)
    assert len(list_institutions("animal_and_livestock")) >= 2
    assert len(list_standards("governance_and_standards")) >= 5

def test_manager_exposes_institution_and_standards_discovery():
    manager = get_manager()
    assert len(manager.list_official_institutions()) == len(INSTITUTIONS)
    assert len(manager.list_official_standards()) == len(STANDARDS)
    assert manager.get_official_institution("woah")["slug"] == "woah"
    assert manager.official_inventory()["institution_count"] == len(INSTITUTIONS)
