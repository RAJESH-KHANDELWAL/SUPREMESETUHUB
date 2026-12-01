from __future__ import annotations


from ..official_domain_catalog import (
    FAO_THEMATIC_AREAS,
    FAOSTAT_DOMAINS,
    get_official_inventory,
)


def test_official_inventory_has_source_provenance():
    inventory = get_official_inventory()
    assert inventory["source_authority"] == "Food and Agriculture Organization of the United Nations (FAO)"
    assert inventory["sources"]["fao_thematic_areas"] == "https://www.fao.org/themes/en"
    assert inventory["sources"]["faostat"] == "https://www.fao.org/faostat/en/"


def test_official_inventory_counts_match_catalogues():
    inventory = get_official_inventory()
    assert inventory["fao_thematic_area_count"] == len(FAO_THEMATIC_AREAS)
    assert inventory["faostat_domain_count"] == len(FAOSTAT_DOMAINS)
    assert len(set(FAO_THEMATIC_AREAS)) == len(FAO_THEMATIC_AREAS)
    assert len(set(FAOSTAT_DOMAINS)) == len(FAOSTAT_DOMAINS)


def test_official_classifications_remain_separate():
    inventory = get_official_inventory()
    assert "distinct official source classifications" in inventory["classification_note"]
    assert inventory["live_data_verified"] is False
    assert inventory["provider_connections_verified"] is False
