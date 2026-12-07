"""Offline contract tests for the Google ENGINE product index."""
import unittest

from . import product_catalog


class ProductCatalogTests(unittest.TestCase):
    def test_layer_and_products(self):
        index = product_catalog.load_index()
        self.assertEqual(index["layer"], "ENGINE")
        self.assertEqual(len(product_catalog.list_products()), index["layer_package_count"])
        self.assertGreater(len(product_catalog.list_products()), 0)

    def test_core_alignment_and_supplemental_inventory(self):
        index = product_catalog.load_index()
        self.assertEqual(index["canonical_core_product_count"], 129)
        self.assertEqual(index["supplemental_engine_namespace_count"], 18)
        self.assertEqual(index["layer_package_count"], 147)

    def test_unique_product_ids_and_folders(self):
        rows = product_catalog.list_products()
        ids = [row["product_id"] for row in rows]
        folders = [row["folder"] for row in rows]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(folders), len(set(folders)))

    def test_list_products_filters_all_supported_mapping_statuses(self):
        rows = product_catalog.load_index()["product_ecosystems"]
        statuses = (
            "NOT_YET_VERIFIED",
            "OFFICIAL_TECHNICAL_EVIDENCE_FOUND",
            "REPOSITORY_CONTRACT_ONLY",
            "LIVE_INTEGRATION_VERIFIED",
        )
        for status in statuses:
            with self.subTest(status=status):
                expected = [row for row in rows if row["technical_mapping_status"] == status]
                self.assertEqual(product_catalog.list_products(status), expected)

    def test_list_products_rejects_invalid_mapping_status(self):
        with self.assertRaisesRegex(ValueError, "INVALID_ENGINE_TECHNICAL_MAPPING_STATUS"):
            product_catalog.list_products("INVALID_STATUS")

    def test_list_products_rejects_non_string_mapping_status(self):
        with self.assertRaisesRegex(ValueError, "INVALID_ENGINE_TECHNICAL_MAPPING_STATUS"):
            product_catalog.list_products(123)

    def test_lookup_requires_a_valid_id(self):
        with self.assertRaisesRegex(ValueError, "VALID_ENGINE_PRODUCT_ID_REQUIRED"):
            product_catalog.get_product("  ")

    def test_rejects_boolean_layer_package_count(self):
        data = product_catalog.load_index()
        data["layer_package_count"] = True
        with self.assertRaisesRegex(ValueError, "ENGINE_LAYER_PACKAGE_COUNT_MUST_BE_NON_NEGATIVE_INTEGER"):
            product_catalog._validate_index(data)

    def test_rejects_index_count_mismatch(self):
        data = product_catalog.load_index()
        data["layer_package_count"] += 1
        with self.assertRaisesRegex(ValueError, "ENGINE_PRODUCT_INDEX_COUNT_MISMATCH"):
            product_catalog._validate_index(data)

    def test_rejects_blank_product_name(self):
        data = product_catalog.load_index()
        data["product_ecosystems"][0]["product_name"] = " "
        with self.assertRaisesRegex(ValueError, "ENGINE_PRODUCT_NAME_REQUIRED"):
            product_catalog._validate_index(data)

    def test_rejects_folder_path_separators(self):
        data = product_catalog.load_index()
        data["product_ecosystems"][0]["folder"] = "google_bad\\folder_engine_ecosystem"
        with self.assertRaisesRegex(ValueError, "INVALID_ENGINE_PRODUCT_FOLDER"):
            product_catalog._validate_index(data)

    def test_rejects_product_path_folder_mismatch(self):
        data = product_catalog.load_index()
        data["product_ecosystems"][0]["path"] = "backend/other/location"
        with self.assertRaisesRegex(ValueError, "ENGINE_PRODUCT_PATH_FOLDER_MISMATCH"):
            product_catalog._validate_index(data)

    def test_rejects_whitespace_padded_product_id(self):
        data = product_catalog.load_index()
        data["product_ecosystems"][0]["product_id"] = " gmail "
        with self.assertRaisesRegex(ValueError, "ENGINE_PRODUCT_ID_REQUIRED"):
            product_catalog._validate_index(data)

    def test_rejects_duplicate_product_ids(self):
        data = product_catalog.load_index()
        data["product_ecosystems"][1]["product_id"] = data["product_ecosystems"][0]["product_id"]
        with self.assertRaisesRegex(ValueError, "DUPLICATE_ENGINE_PRODUCT_ID"):
            product_catalog._validate_index(data)

    def test_rejects_invalid_live_connection_flag(self):
        data = product_catalog.load_index()
        data["product_ecosystems"][0]["live_connection_verified"] = "false"
        with self.assertRaisesRegex(ValueError, "ENGINE_LIVE_CONNECTION_FLAG_MUST_BE_BOOLEAN"):
            product_catalog._validate_index(data)

    def test_rejects_supplemental_count_mismatch(self):
        data = product_catalog.load_index()
        data["supplemental_engine_namespace_count"] += 1
        with self.assertRaisesRegex(ValueError, "ENGINE_SUPPLEMENTAL_NAMESPACE_COUNT_MISMATCH"):
            product_catalog._validate_index(data)

    def test_rejects_canonical_count_mismatch(self):
        data = product_catalog.load_index()
        data["canonical_core_product_count"] -= 1
        with self.assertRaisesRegex(ValueError, "ENGINE_CANONICAL_CORE_PRODUCT_COUNT_MISMATCH"):
            product_catalog._validate_index(data)

    def test_rejects_unclassified_supplemental_product(self):
        data = product_catalog.load_index()
        supplemental = next(row for row in data["product_ecosystems"] if row.get("inventory_class") == "SUPPLEMENTAL_ENGINE_NAMESPACE")
        supplemental.pop("inventory_class")
        with self.assertRaisesRegex(ValueError, "ENGINE_SUPPLEMENTAL_PRODUCT_MISSING_CLASSIFICATION"):
            product_catalog._validate_index(data)

    def test_rejects_unknown_inventory_classification(self):
        data = product_catalog.load_index()
        data["product_ecosystems"][0]["inventory_class"] = "UNRECOGNIZED"
        with self.assertRaisesRegex(ValueError, "INVALID_ENGINE_INVENTORY_CLASS"):
            product_catalog._validate_index(data)


if __name__ == "__main__":
    unittest.main()
