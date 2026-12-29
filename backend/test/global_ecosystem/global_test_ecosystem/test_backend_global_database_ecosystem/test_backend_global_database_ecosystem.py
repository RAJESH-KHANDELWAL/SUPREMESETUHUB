"""Manifest contract test for py_backend_global_database_ecosystem."""
from backend.py.global_ecosystem.global_py_ecosystem.py_backend_global_database_ecosystem.py_backend_global_database_ecosystem import PyBackendGlobalDatabaseEcosystem
from pathlib import Path

def test_global_database_manifest():
    m = PyBackendGlobalDatabaseEcosystem.manifest()
    assert m["name"] == "py_backend_global_database_ecosystem"
    assert m["layer"] == "global_database"
    assert m["scope"] == "backend"
    assert m["language"] == "python"
    assert m["global"] is True
    assert m["ready"] is True
    assert Path(m["entry_file"]).is_file()
    assert Path(m["directory"]).is_dir()

import unittest

from backend.database.global_ecosystem.global_database_ecosystem.manager import GlobalDatabaseEcosystemManager
from backend.database.global_ecosystem.global_database_ecosystem.models import DatabaseEcosystemIdentity


class TestGlobalDatabaseEcosystemManager(unittest.TestCase):
    def setUp(self):
        self.manager = GlobalDatabaseEcosystemManager()

    def test_root_and_status(self):
        status = self.manager.status()
        self.assertTrue(status["success"])
        self.assertEqual(status["layer"], "DATABASE")
        self.assertEqual(status["ecosystem_id"], "GLOBAL-DATABASE-ECOSYSTEM")
        self.assertGreater(status["count"], 1)

    def test_health_does_not_claim_live_database_connection(self):
        health = self.manager.health()
        self.assertTrue(health["success"])
        self.assertFalse(health["database_connections_verified"])
        self.assertFalse(health["migrations_verified"])

    def test_hierarchy_tree_and_connection_map(self):
        tree = self.manager.tree()
        graph = self.manager.connection_map()
        self.assertTrue(tree["success"])
        self.assertEqual(tree["tree"]["ecosystem_id"], self.manager.ROOT_ID)
        self.assertEqual(graph["node_count"], self.manager.registry.count())
        self.assertEqual(graph["edge_count"], graph["node_count"] - 1)

    def test_lookup_by_id_and_name(self):
        self.assertIsNotNone(self.manager.get("GLOBAL-AWS-DATABASE-ECOSYSTEM"))
        self.assertIsNotNone(self.manager.get("GLOBAL AWS DATABASE ECOSYSTEM"))
        self.assertTrue(self.manager.exists(self.manager.ROOT_ID))

    def test_register_child_and_reject_duplicate(self):
        item = DatabaseEcosystemIdentity(
            ecosystem_id="TEST-DATABASE-NODE", name="Test Database Node",
            parent_id=self.manager.ROOT_ID,
        )
        self.assertTrue(self.manager.register(item)["success"])
        self.assertEqual(self.manager.register(item)["error"], "ECOSYSTEM_ALREADY_EXISTS")

from backend.database.global_ecosystem.global_database_ecosystem.ecosystem_registry import DatabaseEcosystemRegistry
from backend.database.global_ecosystem.global_database_ecosystem.registry import GlobalDatabaseEcosystemRegistry as ProviderRegistry


class TestDatabaseRegistries(unittest.TestCase):
    def test_hierarchy_registry_enforces_parent(self):
        registry = DatabaseEcosystemRegistry()
        with self.assertRaises(ValueError):
            registry.register({"ecosystem_id": "CHILD", "name": "Child", "parent_id": "MISSING"})

    def test_provider_registry_lists_expected_adapters(self):
        providers = ProviderRegistry.list_providers()
        ids = {item["provider_id"] for item in providers}
        self.assertEqual(ids, {"google", "aws", "microsoft", "proton", "mega"})
        self.assertTrue(all(item["connection_status"] == "not_configured" for item in providers))

    def test_provider_lookup(self):
        provider = ProviderRegistry.get_provider("google")
        self.assertEqual(provider.describe()["provider_id"], "google")

    def test_provider_lookup_rejects_unknown(self):
        with self.assertRaises(KeyError):
            ProviderRegistry.get_provider("unknown")

    def test_manager_exposes_provider_discovery(self):
        manager = GlobalDatabaseEcosystemManager()
        self.assertEqual(len(manager.list_providers()), 5)

if __name__ == "__main__":
    unittest.main()
