"""Regression tests for the global monitoring metadata catalog."""
import unittest
from backend.monitoring.global_ecosystem.global_monitoring_ecosystem import get_manager

class GlobalMonitoringEcosystemTests(unittest.TestCase):
    def test_health_does_not_claim_live_telemetry(self):
        report = get_manager().health()
        self.assertTrue(report["healthy"])
        self.assertFalse(report["telemetry_collection_verified"])
        self.assertTrue(all(report["checks"].values()))

    def test_validates_metrics_and_logs(self):
        manager = get_manager()
        for category in ("metrics", "logs"):
            self.assertEqual(manager.validate_record({"category": category, "name": "Example"})["category"], category)

    def test_rejects_unknown_category(self):
        with self.assertRaises(ValueError):
            get_manager().validate_record({"category": "unknown", "name": "Example"})

if __name__ == "__main__":
    unittest.main()
