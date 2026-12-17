"""Regression tests for the global compute metadata catalog."""
import unittest
from backend.compute.global_ecosystem.global_compute_ecosystem import get_manager

class GlobalComputeEcosystemTests(unittest.TestCase):
    def test_health_is_metadata_only(self):
        report = get_manager().health()
        self.assertTrue(report["healthy"])
        self.assertFalse(report["live_resource_verified"])
        self.assertTrue(all(report["checks"].values()))

    def test_validates_vm_and_gpu_categories(self):
        manager = get_manager()
        for category in ("virtual_machine", "gpu_accelerator"):
            self.assertEqual(manager.validate_record({"category": category, "name": "Example"})["category"], category)

    def test_rejects_unknown_category(self):
        with self.assertRaises(ValueError):
            get_manager().validate_record({"category": "unknown", "name": "Example"})

if __name__ == "__main__":
    unittest.main()
