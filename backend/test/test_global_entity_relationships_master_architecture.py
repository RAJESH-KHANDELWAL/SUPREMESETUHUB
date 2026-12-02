"""Tests for the master entity-relationship catalogs and architecture boundaries."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "core" / "global_ecosystem" / "global_core_ecosystem" / "global_entity_relationships_core_ecosystem"
API = ROOT / "api" / "global_ecosystem" / "global_api_ecosystem" / "global_entity_relationships_api_ecosystem"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_project_taxonomy_is_separated_from_official_classifications():
    families = load(CORE / "taxonomy/domain_families/catalog.json")
    entities = load(CORE / "taxonomy/entity_classes/catalog.json")
    predicates = load(CORE / "taxonomy/relationship_predicates/catalog.json")
    assert families["status"] == "PROJECT_TAXONOMY_FOUNDATION"
    assert entities["status"] == "PROJECT_TAXONOMY_DRAFT"
    assert predicates["status"] == "PROJECT_TAXONOMY_DRAFT"
    assert len(families["families"]) >= 30
    assert len(entities["records"]) >= 100
    assert len(predicates["records"]) >= 80
    assert all(x["official_universal_classification"] is False for x in families["families"])


def test_source_registry_classifies_sources_and_keeps_integrations_disabled():
    catalog = load(CORE / "sources/official_authorities/catalog.json")
    assert catalog["status"] == "CURATED_NOT_EXHAUSTIVE"
    assert len(catalog["records"]) >= 20
    assert all(x["integration_status"] == "NOT_IMPLEMENTED" for x in catalog["records"])
    assert all(x["live_validation_status"] == "NOT_RUN" for x in catalog["records"])


def test_api_provider_catalog_does_not_claim_live_integrations():
    catalog = load(API / "global_entity_relationships_official_api_inventory.json")
    assert len(catalog["apis"]) >= 9
    assert all(x["integration_status"] == "NOT_IMPLEMENTED" for x in catalog["apis"])
    assert all(x["credentials_status"] == "NOT_CONFIGURED" for x in catalog["apis"])


def test_master_architecture_declares_separate_core_and_api_boundaries():
    core = load(CORE / "architecture/architecture_manifest.json")
    api = load(API / "architecture/architecture_manifest.json")
    assert core["ecosystem"] == "CORE"
    assert api["ecosystem"] == "API"
    assert core["implementation_boundary"]["production_ready"] is False
    assert api["implementation_boundary"]["production_ready"] is False


def test_python_and_php_managers_exist_for_major_core_and_api_packages():
    for root, folders in [
        (CORE, ["architecture", "taxonomy", "taxonomy/domain_families", "taxonomy/entity_classes", "taxonomy/relationship_predicates", "sources/official_authorities", "standards", "identity", "graph", "provenance", "governance", "jurisdiction", "lifecycle", "validation", "quality"]),
        (API, ["architecture", "contracts/entity", "contracts/relationship", "endpoints/entity", "endpoints/relationship", "integration/providers", "security/authentication", "security/authorization", "events/webhooks", "observability/audit", "developer_experience/sdk"]),
    ]:
        for folder in folders:
            assert (root / folder / "manager.py").is_file(), f"{root}/{folder}/manager.py"
            assert (root / folder / "manager.php").is_file(), f"{root}/{folder}/manager.php"
