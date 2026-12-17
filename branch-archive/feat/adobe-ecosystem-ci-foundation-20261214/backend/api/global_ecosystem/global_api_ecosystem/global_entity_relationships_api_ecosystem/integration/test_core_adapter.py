"""Runtime contract tests for API-to-CORE delegation."""

import unittest

from .core_adapter import integration_status, validate_relationship


class CoreAdapterTests(unittest.TestCase):
    def test_core_is_reachable_through_api_adapter(self):
        result = integration_status()
        self.assertTrue(result["success"])
        self.assertEqual(result["integration"], "API_TO_CORE_IN_PROCESS")
        self.assertFalse(result["relationship_claims_independently_verified"])

    def test_valid_record_is_delegated_to_core_policy(self):
        record = {
            "relationship_id": "adapter-test-1",
            "source_entity_id": "entity-a",
            "target_entity_id": "entity-b",
            "relationship_type": "owns",
            "verification_status": "VERIFIED",
            "source_urls": ["https://example.org/evidence"],
            "metadata": {},
        }
        result = validate_relationship(record)
        self.assertTrue(result["success"])
        self.assertTrue(result["valid"])
        self.assertFalse(result["live_relationship_verified"])

    def test_invalid_record_is_rejected_by_core_policy(self):
        record = {
            "relationship_id": "adapter-test-2",
            "source_entity_id": "entity-a",
            "target_entity_id": "entity-a",
            "relationship_type": "owns",
            "verification_status": "UNVERIFIED",
        }
        result = validate_relationship(record)
        self.assertFalse(result["success"])
        self.assertFalse(result["valid"])


if __name__ == "__main__":
    unittest.main()
