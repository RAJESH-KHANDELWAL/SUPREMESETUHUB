"""Contract tests for Global Entity Relationships CORE."""
import json
import unittest
from pathlib import Path
from .catalog import ROOT_ID,get_catalog,list_categories,RELATIONSHIP_TYPES
from .manager import get_manager
from .policy import RelationshipPolicy,RelationshipPolicyError

class GlobalEntityRelationshipsCoreTests(unittest.TestCase):
    def test_root_name_and_id_standard(self):
        root=get_catalog()[0]
        self.assertEqual(root["ecosystem_id"],ROOT_ID)
        self.assertTrue(root["name"].startswith("GLOBAL "))
        self.assertTrue(root["name"].endswith(" CORE ECOSYSTEM"))
    def test_all_children_follow_global_subject_core_standard(self):
        children=list_categories()
        self.assertEqual(len(children),38)
        self.assertEqual(len({item["ecosystem_id"] for item in children}),38)
        self.assertEqual(len({item["category"] for item in children}),38)
        catalog_children=get_catalog()[1:]
        for item in catalog_children:
            self.assertTrue(item["name"].startswith("GLOBAL "))
            self.assertTrue(item["name"].endswith(" CORE ECOSYSTEM"))
            self.assertTrue(item["ecosystem_id"].startswith("GLOBAL-"))
            self.assertTrue(item["ecosystem_id"].endswith("-CORE-ECOSYSTEM"))
            self.assertEqual(item["parent_id"],ROOT_ID)
    def test_manager_and_tree(self):
        manager=get_manager()
        self.assertEqual(manager.status()["category_count"],38)
        self.assertTrue(manager.tree()["success"])
        self.assertEqual(manager.registry.count(),37)
        self.assertEqual(manager.health()["duplicate_ids"],0)
    def test_relationship_types_are_unique_and_canonical(self):
        self.assertEqual(len(RELATIONSHIP_TYPES),len(set(RELATIONSHIP_TYPES)))
        self.assertEqual(len(RELATIONSHIP_TYPES),21)
    def test_verified_claim_requires_absolute_source_url(self):
        item={"relationship_id":"r1","source_entity_id":"e1","target_entity_id":"e2","relationship_type":"owns","verification_status":"VERIFIED","source_urls":["https://example.com/evidence"]}
        self.assertTrue(RelationshipPolicy.validate(item))
        for invalid in ([],["not-a-url"],["ftp://example.com/file"]):
            with self.subTest(invalid=invalid):
                with self.assertRaises(RelationshipPolicyError):
                    RelationshipPolicy.validate({**item,"source_urls":invalid})
    def test_incomplete_or_malformed_relationships_are_rejected(self):
        invalid_records=(None,[],{},{"relationship_id":"r","source_entity_id":" ","target_entity_id":"b","relationship_type":"owns"},{"relationship_id":"r","source_entity_id":"a","target_entity_id":"b","relationship_type":"unknown"},{"relationship_id":"r","source_entity_id":"a","target_entity_id":"b","relationship_type":"owns","verification_status":"made-up"},{"relationship_id":"r","source_entity_id":"a","target_entity_id":"b","relationship_type":"owns","metadata":[]})
        for record in invalid_records:
            with self.subTest(record=record):
                with self.assertRaises(RelationshipPolicyError):
                    RelationshipPolicy.validate(record)
    def test_self_edge_rejected(self):
        item={"relationship_id":"r2","source_entity_id":"e1","target_entity_id":"e1","relationship_type":"owns","verification_status":"UNVERIFIED"}
        with self.assertRaises(RelationshipPolicyError):
            RelationshipPolicy.validate(item)
    def test_master_module_index_and_central_registry_are_registered(self):
        backend_root=Path(__file__).resolve().parents[4]
        master=json.loads((backend_root/"GLOBAL_SUPREME_ECOSYSTEM_CATALOG.json").read_text(encoding="utf-8"))
        module_id="GLOBAL-ENTITY-RELATIONSHIPS-CORE-ECOSYSTEM"
        entry=next((item for item in master["ecosystem_module_index"]["modules"] if item.get("ecosystem_id")==module_id),None)
        self.assertIsNotNone(entry)
        self.assertEqual(entry["category_count"],38)
        self.assertFalse(entry["live_connection_verified"])
        central=(backend_root/"core/global_ecosystem/global_core_ecosystem/manager.py").read_text(encoding="utf-8")
        self.assertIn(module_id,central)
        self.assertIn("GLOBAL ENTITY RELATIONSHIPS CORE ECOSYSTEM",central)
    def test_master_catalog_reference_read_only_2468(self):
        reference=get_manager().master_catalog_reference()
        self.assertEqual(reference["target_unique_entries"],2468)
        self.assertEqual(reference["owner_layer"],"GLOBAL_ENGINE_ECOSYSTEM")
        self.assertEqual(reference["access_mode"],"READ_ONLY_ON_DEMAND")

if __name__=="__main__":
    unittest.main()
