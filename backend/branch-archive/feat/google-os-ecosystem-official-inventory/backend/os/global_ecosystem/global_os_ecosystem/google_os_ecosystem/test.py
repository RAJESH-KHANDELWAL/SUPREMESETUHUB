"""Tests for the Google OS Ecosystem catalogue; standard-library only."""

import unittest

try:
    from .manager import get_catalog, get_product, validate_catalog
except ImportError:  # direct execution: python test.py
    from manager import get_catalog, get_product, validate_catalog


class GoogleOsEcosystemTests(unittest.TestCase):
    def test_catalog_has_records(self):
        self.assertGreater(len(get_catalog()["records"]), 0)

    def test_catalog_structure_is_valid(self):
        self.assertEqual(validate_catalog(), [])

    def test_android_record_exists(self):
        self.assertEqual(get_product("android")["name"], "Android")

    def test_android_auto_is_not_misclassified_as_os(self):
        self.assertEqual(
            get_product("android_auto")["classification"],
            "adjacent_projection_experience_not_an_os",
        )

    def test_unknown_product_returns_none(self):
        self.assertIsNone(get_product("not-a-real-record"))


if __name__ == "__main__":
    unittest.main()
