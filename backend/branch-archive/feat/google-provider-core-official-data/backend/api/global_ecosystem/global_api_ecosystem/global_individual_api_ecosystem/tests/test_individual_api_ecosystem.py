import unittest

from ..catalog import get_catalog, get_modules, get_module
from ..policy import declared_adult_safety_boundary, redact_metadata

class IndividualAPIEcosystemTests(unittest.TestCase):
    def test_catalog_has_29_domain_modules(self):
        self.assertEqual(get_catalog()["module_count"], 29)
        self.assertEqual(len(get_modules()), 29)

    def test_module_lookup_accepts_id_and_folder(self):
        module = get_modules()[0]
        self.assertEqual(get_module(module["module_id"])["api_folder"], module["api_folder"])
        self.assertIsNotNone(get_module(module["api_folder"]))

    def test_metadata_redaction(self):
        self.assertEqual(redact_metadata({"access_token": "secret"})["access_token"], "[REDACTED]")

    def test_adult_safety_requires_declared_adult_and_consent(self):
        self.assertFalse(declared_adult_safety_boundary(adults_declared=False, consent_declared=True)["allowed_for_review"])
        self.assertTrue(declared_adult_safety_boundary(adults_declared=True, consent_declared=True)["allowed_for_review"])

if __name__ == "__main__":
    unittest.main()
