from pathlib import Path

from ..catalog import get_catalog
from ..domain_catalog import list_domains


def test_core_catalog_has_stable_subject_and_api_counterpart():
    catalog = get_catalog()
    assert catalog["subject_name"] == "GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL"
    assert catalog["api_ecosystem_id"] == "GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-API-ECOSYSTEM"


def test_official_domain_inventory_covers_every_core_domain():
    root = Path(__file__).resolve().parents[1]
    inventory = (root / "OFFICIAL_DOMAIN_INVENTORY.md").read_text(encoding="utf-8")
    domains = list_domains()
    assert len(domains) == 12
    for domain in domains:
        assert domain["domain_id"] in inventory
        assert domain["name"] in inventory
