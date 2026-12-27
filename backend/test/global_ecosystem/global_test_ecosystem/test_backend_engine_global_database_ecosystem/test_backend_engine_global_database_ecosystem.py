"""Unit tests for Backend Engine database provider orchestration."""
import unittest

from backend.engine.global_ecosystem.global_engine_ecosystem.database.global_ecosystem.global_database_ecosystem.manager import (
    DatabaseEngineEcosystemManager,
)
from backend.engine.global_ecosystem.global_engine_ecosystem.database.manager import (
    DatabaseEngineManager,
)


class TestDatabaseEngineEcosystemManager(unittest.TestCase):
    def setUp(self):
        self.manager = DatabaseEngineEcosystemManager()

    def test_provider_catalog_discovers_database_owned_adapters(self):
        result = self.manager.provider_catalog()
        self.assertTrue(result["success"])
        self.assertEqual(result["owner"], "backend.database.global_ecosystem.global_database_ecosystem")
        self.assertGreaterEqual(result["count"], 1)
        self.assertFalse(result["connection_attempted"])

    def test_provider_resolution_does_not_connect(self):
        result = self.manager.resolve_provider("google")
        self.assertTrue(result["success"])
        self.assertEqual(result["status"], "RESOLVED_NOT_CONNECTED")
        self.assertFalse(result["connection_attempted"])
        self.assertFalse(result["execution_started"])

    def test_unknown_provider_is_reported(self):
        result = self.manager.resolve_provider("unknown-provider")
        self.assertFalse(result["success"])
        self.assertEqual(result["status"], "PROVIDER_NOT_FOUND")

    def test_health_does_not_claim_live_database_health(self):
        result = self.manager.health()
        self.assertIn(result["status"], {"STRUCTURALLY_HEALTHY", "DEGRADED"})
        self.assertFalse(result["provider_connections_verified"])
        self.assertFalse(result["database_persistence_verified"])

    def test_domain_manager_exposes_ecosystem(self):
        manager = DatabaseEngineManager()
        result = manager.status()
        self.assertIn("ecosystem", result)
        self.assertIn("provider_count", result)


if __name__ == "__main__":
    unittest.main()
