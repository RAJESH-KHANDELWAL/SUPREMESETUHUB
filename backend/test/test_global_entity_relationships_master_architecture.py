"""Contract tests for the Global Entity Relationships master architecture."""
import json
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
CORE = ROOT / "core" / "global_ecosystem" / "global_core_ecosystem" / "global_entity_relationships_core_ecosystem"
API = ROOT / "api" / "global_ecosystem" / "global_api_ecosystem" / "global_entity_relationships_api_ecosystem"


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


class GlobalEntityRelationshipsMasterArchitectureTests(unittest.TestCase):
    def test_project_taxonomy_is_separated_from_official_classifications(self):
        families = load(CORE / "taxonomy/domain_families/catalog.json")
        entities = load(CORE / "taxonomy/entity_classes/catalog.json")
        predicates = load(CORE / "taxonomy/relationship_predicates/catalog.json")
        self.assertEqual(families["status"], "PROJECT_TAXONOMY_FOUNDATION")
        self.assertEqual(entities["status"], "PROJECT_TAXONOMY_DRAFT")
        self.assertEqual(predicates["status"], "PROJECT_TAXONOMY_DRAFT")
        self.assertGreaterEqual(len(families["families"]), 30)
        self.assertGreaterEqual(len(entities["records"]), 100)
        self.assertTrue(all(x.get("proposed_definition") for x in entities["records"]))
        self.assertTrue(all(x.get("official_mapping_status") == "NOT_MAPPED" for x in entities["records"]))
        self.assertGreaterEqual(len(predicates["records"]), 80)
        self.assertTrue(all(x.get("proposed_definition") for x in predicates["records"]))
        self.assertTrue(all(x.get("default_verification_status") == "UNVERIFIED" for x in predicates["records"]))
        mappings = load(CORE / "taxonomy/classification_mappings/catalog.json")
        identifiers = load(CORE / "identity/identifier_namespaces/catalog.json")
        coverage = load(CORE / "jurisdiction/registry_coverage/catalog.json")
        self.assertGreaterEqual(len(mappings["records"]), 10)
        self.assertGreaterEqual(len(identifiers["records"]), 8)
        self.assertGreaterEqual(len(coverage["records"]), 8)
        source_registry = load(CORE / "sources/official_authorities/catalog.json")
        source_ids = {item["id"] for item in source_registry["records"]}
        for collection in (mappings["records"], identifiers["records"], coverage["records"]):
            for item in collection:
                for field in ("authority_id", "source_id"):
                    if item.get(field):
                        self.assertIn(item[field], source_ids, f"unresolved {field}: {item[field]}")
        self.assertTrue(all(x["official_universal_classification"] is False for x in families["families"]))

    def test_entity_and_predicate_ids_are_unique_and_inverse_links_are_closed(self):
        entities = load(CORE / "taxonomy/entity_classes/catalog.json")["records"]
        predicates = load(CORE / "taxonomy/relationship_predicates/catalog.json")["records"]
        entity_ids = [x["id"] for x in entities]
        predicate_ids = [x["id"] for x in predicates]
        self.assertEqual(len(entity_ids), len(set(entity_ids)))
        self.assertEqual(len(predicate_ids), len(set(predicate_ids)))
        by_id = {x["id"]: x for x in predicates}
        for predicate in predicates:
            inverse_id = predicate.get("inverse_predicate_id")
            if inverse_id:
                self.assertIn(inverse_id, by_id)
                self.assertEqual(by_id[inverse_id].get("inverse_predicate_id"), predicate["id"])

    def test_source_registry_classifies_sources_and_keeps_integrations_disabled(self):
        catalog = load(CORE / "sources/official_authorities/catalog.json")
        self.assertEqual(catalog["status"], "CURATED_NOT_EXHAUSTIVE")
        self.assertGreaterEqual(len(catalog["records"]), 20)
        self.assertTrue(all(x["integration_status"] == "NOT_IMPLEMENTED" for x in catalog["records"]))
        self.assertTrue(all(x["live_validation_status"] == "NOT_RUN" for x in catalog["records"]))
        standards = load(CORE / "standards/catalog.json")
        self.assertEqual(standards["status"], "CURATED_REFERENCE_ONLY_NOT_EXHAUSTIVE")
        self.assertEqual(len(standards["standards"]), 14)
        source_ids = {item["id"] for item in load(CORE / "sources/official_authorities/catalog.json")["records"]}
        self.assertTrue(all(item["source_id"] in source_ids for item in standards["standards"]))
        standards_spec = importlib.util.spec_from_file_location(
            "core_standards_manager", CORE / "standards/manager.py"
        )
        standards_module = importlib.util.module_from_spec(standards_spec)
        standards_spec.loader.exec_module(standards_module)
        standards_manager = standards_module.get_manager()
        self.assertEqual(len(standards_manager.load_catalog()["standards"]), 14)
        self.assertEqual(standards_manager.status()["standard_count"], 14)
        quality = load(CORE / "quality/catalog.json")
        self.assertEqual(quality["status"], "DRAFT_WITH_OPEN_REVIEW_ITEMS")
        self.assertEqual(quality["metrics"]["entity_class_count"], len(load(CORE / "taxonomy/entity_classes/catalog.json")["records"]))
        self.assertEqual(quality["metrics"]["relationship_predicate_count"], len(load(CORE / "taxonomy/relationship_predicates/catalog.json")["records"]))
        self.assertEqual(quality["metrics"]["unresolved_inverse_predicate_ids"], ["has_parent"])
        quality_spec = importlib.util.spec_from_file_location(
            "core_taxonomy_quality_manager", CORE / "quality/manager.py"
        )
        quality_module = importlib.util.module_from_spec(quality_spec)
        quality_spec.loader.exec_module(quality_module)
        quality_manager = quality_module.get_manager()
        self.assertEqual(quality_manager.status()["finding_count"], 5)
        self.assertEqual(quality_manager.status()["open_finding_count"], 5)

    def test_api_provider_catalog_does_not_claim_live_integrations(self):
        catalog = load(API / "global_entity_relationships_official_api_inventory.json")
        self.assertGreaterEqual(len(catalog["apis"]), 9)
        self.assertTrue(all(x["integration_status"] == "NOT_IMPLEMENTED" for x in catalog["apis"]))
        self.assertTrue(all(x["credentials_status"] == "NOT_CONFIGURED" for x in catalog["apis"]))
        api_standards_spec = importlib.util.spec_from_file_location(
            "api_standards_adapter", API / "standards/manager.py"
        )
        api_standards_module = importlib.util.module_from_spec(api_standards_spec)
        api_standards_spec.loader.exec_module(api_standards_module)
        api_standards_manager = api_standards_module.get_manager()
        self.assertEqual(api_standards_manager.status()["source_of_truth"], "CORE")
        self.assertEqual(api_standards_manager.status()["standard_count"], 14)
        self.assertEqual(len(api_standards_manager.load_catalog()["standards"]), 14)

    def test_master_architecture_declares_separate_core_and_api_boundaries(self):
        core_manifest = load(CORE / "architecture/architecture_manifest.json")
        api_manifest = load(API / "architecture/architecture_manifest.json")
        self.assertEqual(core_manifest["ecosystem"], "CORE")
        self.assertEqual(api_manifest["ecosystem"], "API")
        self.assertFalse(core_manifest["implementation_boundary"]["production_ready"])
        self.assertFalse(api_manifest["implementation_boundary"]["production_ready"])
        for root, manifest in ((CORE, core_manifest), (API, api_manifest)):
            layer_root = root / "architecture" / "layers"
            for layer in manifest["layers"]:
                with self.subTest(ecosystem=str(root), layer=layer["id"]):
                    self.assertTrue((layer_root / layer["id"] / "README.md").is_file())
                    self.assertTrue((layer_root / layer["id"] / "manager.py").is_file())
                    self.assertTrue((layer_root / layer["id"] / "manager.php").is_file())
                    layer_spec = importlib.util.spec_from_file_location(
                        f"layer_{manifest['ecosystem']}_{layer['id']}",
                        layer_root / layer["id"] / "manager.py",
                    )
                    layer_module = importlib.util.module_from_spec(layer_spec)
                    layer_spec.loader.exec_module(layer_module)
                    layer_status = layer_module.get_manager().status()
                    self.assertTrue(layer_status["success"])
                    self.assertEqual(layer_status["layer_id"], layer["id"])
            spec = importlib.util.spec_from_file_location(
                f"architecture_manager_{manifest['ecosystem']}", root / "architecture" / "manager.py"
            )
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            status = module.get_manager().status()
            self.assertTrue(status["success"])
            self.assertEqual(status["architecture_layer_count"], len(manifest["layers"]))


    def test_legacy_entity_and_relationship_managers_read_canonical_taxonomy(self):
        entity_spec = importlib.util.spec_from_file_location(
            "core_entity_model_manager",
            CORE / "architecture/entity_model/manager.py",
        )
        entity_module = importlib.util.module_from_spec(entity_spec)
        entity_spec.loader.exec_module(entity_module)
        entity_records = entity_module.get_manager().catalog()
        canonical_entities = load(CORE / "taxonomy/entity_classes/catalog.json")["records"]
        self.assertEqual(len(entity_records), len(canonical_entities))
        self.assertEqual(
            {item["id"] for item in entity_records},
            {item["id"] for item in canonical_entities},
        )
        self.assertTrue(entity_module.get_manager().status()["read_only"])

        relationship_spec = importlib.util.spec_from_file_location(
            "core_relationship_model_manager",
            CORE / "architecture/relationship_model/manager.py",
        )
        relationship_module = importlib.util.module_from_spec(relationship_spec)
        relationship_spec.loader.exec_module(relationship_module)
        relationship_records = relationship_module.get_manager().catalog()
        canonical_predicates = load(CORE / "taxonomy/relationship_predicates/catalog.json")["records"]
        self.assertEqual(len(relationship_records), len(canonical_predicates))
        by_id = {item["id"]: item for item in relationship_records}
        self.assertEqual(len(by_id), len(relationship_records))
        for predicate in relationship_records:
            inverse_id = predicate.get("inverse_predicate_id")
            if inverse_id:
                self.assertIn(inverse_id, by_id)
                self.assertEqual(by_id[inverse_id]["inverse_predicate_id"], predicate["id"])
            else:
                self.assertEqual(
                    predicate.get("inverse_mapping_status"),
                    "UNRESOLVED_REQUIRES_SEMANTIC_REVIEW",
                )
        self.assertTrue(relationship_module.get_manager().status()["read_only"])
        standards_spec = importlib.util.spec_from_file_location(
            "core_architecture_standards_manager", CORE / "architecture/standards/manager.py"
        )
        standards_module = importlib.util.module_from_spec(standards_spec)
        standards_spec.loader.exec_module(standards_module)
        standards_records = standards_module.get_manager().catalog()
        canonical_standards = load(CORE / "standards/catalog.json")["standards"]
        self.assertEqual(len(standards_records), len(canonical_standards))
        self.assertEqual(
            {item["id"] for item in standards_records},
            {item["id"] for item in canonical_standards},
        )

    def test_python_and_php_managers_exist_for_major_core_and_api_packages(self):
        packages = [
            (CORE, ["architecture", "taxonomy", "taxonomy/domain_families", "taxonomy/entity_classes", "taxonomy/relationship_predicates", "taxonomy/classification_mappings", "identity/identifier_namespaces", "jurisdiction/registry_coverage", "sources/official_authorities", "standards", "identity", "graph", "provenance", "governance", "jurisdiction", "lifecycle", "validation", "quality"]),
            (API, ["architecture", "standards", "contracts/entity", "contracts/relationship", "contracts/classification", "endpoints/entity", "endpoints/relationship", "endpoints/classifications", "integration/providers", "security/authentication", "security/authorization", "events/webhooks", "observability/audit", "developer_experience/sdk"]),
        ]
        for root, folders in packages:
            for folder in folders:
                with self.subTest(root=str(root), folder=folder):
                    self.assertTrue((root / folder / "manager.py").is_file())
                    self.assertTrue((root / folder / "manager.php").is_file())
        catalog_packages = [
            (CORE, ["identity", "graph", "provenance", "governance", "jurisdiction", "lifecycle", "validation", "quality"]),
            (API, ["standards", "contracts/entity", "contracts/relationship", "contracts/classification", "endpoints/entity", "endpoints/relationship", "endpoints/classifications", "integration/providers", "security/authentication", "security/authorization", "events/webhooks", "observability/audit", "developer_experience/sdk"]),
        ]
        for root, folders in catalog_packages:
            for folder in folders:
                with self.subTest(catalog_root=str(root), catalog_folder=folder):
                    manager_spec = importlib.util.spec_from_file_location(
                        f"catalog_manager_{root.name}_{folder.replace('/', '_')}",
                        root / folder / "manager.py",
                    )
                    manager_module = importlib.util.module_from_spec(manager_spec)
                    manager_spec.loader.exec_module(manager_module)
                    self.assertTrue(manager_module.get_manager().load_catalog())


if __name__ == "__main__":
    unittest.main()
