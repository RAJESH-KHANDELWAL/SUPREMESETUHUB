"""Offline contract tests for an individual Google ENGINE product namespace."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CATALOG_PATH = ROOT / "catalog_scope.json"
VALID_MAPPING_STATUSES = {
    "OFFICIAL_TECHNICAL_EVIDENCE_FOUND",
    "NO_PUBLIC_API_DOCUMENTED",
    "PRODUCT_RETIRED_OR_MERGED",
    "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED",
    "NOT_YET_VERIFIED",
    "REPOSITORY_CONTRACT_ONLY",
    "LIVE_INTEGRATION_VERIFIED",
}

class ProductCatalogContractTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))

    def test_catalog_has_product_identity_and_engine_scope(self):
        product = self.data["product"]
        self.assertIsInstance(product.get("name"), str)
        self.assertTrue(product["name"].strip())
        self.assertIsInstance(product.get("slug"), str)
        self.assertTrue(product["slug"].strip())
        self.assertIn("engine", self.data["ecosystem"])

    def test_mapping_disposition_matches_documented_classification(self):
        self.assertIn(self.data["mapping_status"], VALID_MAPPING_STATUSES)

    def test_official_source_records_are_well_formed(self):
        sources = self.data.get("official_sources")
        self.assertIsInstance(sources, list)
        for source in sources:
            self.assertIsInstance(source, dict)
            self.assertTrue(source.get("name"))
            self.assertTrue(str(source.get("url", "")).startswith("https://"))

    def test_live_connection_is_never_inferred_from_catalogue_evidence(self):
        # Documentation-only scopes intentionally omit runtime execution metadata.
        # Live connectivity is tracked by the root product index and mapping matrix.
        boundary = self.data.get("execution_boundary")
        if boundary is None:
            self.assertNotIn("live_connection_verified", self.data)
        else:
            self.assertIs(boundary.get("live_connection_verified"), False)

if __name__ == "__main__":
    unittest.main()
