from __future__ import annotations

import unittest

from ..catalog import get_catalog
from ..manager import get_manager, validate_business_record


class GlobalSportsBusinessTests(unittest.TestCase):
    def test_business_catalog_has_real_capability_taxonomy(self):
        catalog = get_catalog()
        self.assertGreaterEqual(len(catalog["service_domains"]), 15)
        self.assertGreaterEqual(len(catalog["work_roles"]), 15)
        self.assertGreaterEqual(len(catalog["business_models"]), 5)

    def test_business_layer_references_canonical_core(self):
        self.assertEqual(get_catalog()["depends_on"], "GLOBAL_SPORTS_CORE")
        self.assertEqual(get_manager().health()["status"], "READY")

    def test_provider_records_require_provenance(self):
        errors = validate_business_record({
            "id": "provider-1",
            "name": "Example",
            "record_type": "provider",
            "source_id": "source",
            "verification_status": "SOURCE_VERIFIED",
        })
        self.assertIn("legal_name is required for provider records", errors)
        self.assertIn("official_source_url is required for provider records", errors)

    def test_unverified_provider_not_preloaded(self):
        catalog = get_catalog()
        self.assertEqual(catalog["provider_directory"], [])
        self.assertFalse(catalog["live_data_enabled"])


if __name__ == "__main__":
    unittest.main()
