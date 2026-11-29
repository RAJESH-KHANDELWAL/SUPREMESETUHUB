from __future__ import annotations

import unittest

from ..catalog import get_catalog, get_india_nsf_snapshot
from ..manager import get_manager, validate_sport_record


class GlobalSportsCoreTests(unittest.TestCase):
    def test_government_snapshot_has_53_records(self):
        records = get_india_nsf_snapshot()
        self.assertEqual(len(records), 53)
        self.assertEqual(len({item["id"] for item in records}), 53)

    def test_every_federation_record_has_provenance(self):
        for record in get_india_nsf_snapshot():
            self.assertEqual(record["source_id"], "IN_MOYAS_RSJ_Q799_2026")
            self.assertEqual(record["verification_status"], "SOURCE_VERIFIED")

    def test_catalog_source_and_counts(self):
        catalog = get_catalog()
        self.assertEqual(catalog["counts"]["india_nsf_snapshot"], 53)
        self.assertIn("sansad.in", catalog["sources"][0]["url"])

    def test_manager_health(self):
        health = get_manager().health()
        self.assertEqual(health["status"], "READY")
        self.assertEqual(health["federation_records"], 53)

    def test_invalid_record_rejected(self):
        self.assertTrue(validate_sport_record({"id": "x"}))


if __name__ == "__main__":
    unittest.main()
