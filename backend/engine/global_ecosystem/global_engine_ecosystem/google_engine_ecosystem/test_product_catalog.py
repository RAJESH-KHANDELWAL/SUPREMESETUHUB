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
            "NO_PUBLIC_API_DOCUMENTED",
            "PRODUCT_RETIRED_OR_MERGED",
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


    def test_final_no_api_and_retired_product_dispositions_are_explicit(self):
        index = product_catalog.load_index()
        root = product_catalog.INDEX_PATH.parent
        import json
        matrix = json.loads((root / "product_engine_mapping_matrix.json").read_text(encoding="utf-8"))
        index_by_folder = {row["folder"]: row for row in index["product_ecosystems"]}
        matrix_by_folder = {row["package"]: row for row in matrix["packages"]}
        expected_no_api = {
            "google_one_engine_ecosystem", "google_news_engine_ecosystem",
            "google_authenticator_engine_ecosystem", "google_art_and_culture_engine_ecosystem",
            "google_family_link_engine_ecosystem", "google_store_engine_ecosystem",
            "google_pixel_engine_ecosystem", "google_youtube_kids_engine_ecosystem",
            "google_youtube_music_engine_ecosystem",
        }
        expected_retired = {
            "google_jamboard_engine_ecosystem", "google_podcasts_engine_ecosystem",
            "google_duo_engine_ecosystem",
        }
        self.assertEqual({p for p, row in matrix_by_folder.items() if row["mapping_status"] == "NO_PUBLIC_API_DOCUMENTED"}, expected_no_api)
        self.assertEqual({p for p, row in matrix_by_folder.items() if row["mapping_status"] == "PRODUCT_RETIRED_OR_MERGED"}, expected_retired)
        for folder, status in (
            *((p, "NO_PUBLIC_API_DOCUMENTED") for p in expected_no_api),
            *((p, "PRODUCT_RETIRED_OR_MERGED") for p in expected_retired),
        ):
            row = matrix_by_folder[folder]
            self.assertEqual(index_by_folder[folder]["technical_mapping_status"], status)
            self.assertTrue(row["mapping_status_reason"].strip())
            self.assertTrue(row["official_technical_sources"])
            self.assertTrue(all(source["source_owner"] == "Google" and source["url"].startswith("https://") and source["evidence"].strip() for source in row["official_technical_sources"]))
            self.assertTrue(all(source.get("evidence_type") and source.get("evidence_role") for source in row["official_technical_sources"]))
            self.assertTrue(all(source["evidence_role"] in {"DISPOSITION_SUPPORT", "RELATED_API_NOT_EQUIVALENT"} for source in row["official_technical_sources"]))
            self.assertEqual(row["engine_capabilities"], [])
            self.assertIs(row["live_integration_verified"], False)
            self.assertIn("reviewed 2026-12-08", row["notes"].lower())
        self.assertEqual(index_by_folder["google_youtube_kids_engine_ecosystem"]["product_name"], "YouTube Kids")
        self.assertEqual(index_by_folder["google_youtube_music_engine_ecosystem"]["product_name"], "YouTube Music")


    def test_matrix_index_and_package_scope_evidence_stay_in_sync(self):
        root = product_catalog.INDEX_PATH.parent
        import json

        index = product_catalog.load_index()
        matrix = json.loads(
            (root / "product_engine_mapping_matrix.json").read_text(encoding="utf-8")
        )
        index_by_folder = {
            row["folder"]: row for row in index["product_ecosystems"]
        }
        matrix_by_folder = {
            row["package"]: row for row in matrix["packages"]
        }
        actual_folders = {
            item.name for item in root.iterdir()
            if item.is_dir()
            and item.name.startswith("google_")
            and item.name.endswith("_engine_ecosystem")
        }
        # Split PRs validate every package actually present in the batch; the
        # full integrated inventory remains strict when all 147 folders exist.
        if len(actual_folders) == len(index_by_folder):
            self.assertEqual(set(index_by_folder), set(matrix_by_folder))
        else:
            self.assertTrue(actual_folders.issubset(index_by_folder))
            self.assertTrue(actual_folders.issubset(matrix_by_folder))

        for folder in sorted(actual_folders):
            mapping = matrix_by_folder[folder]
            with self.subTest(package=folder):
                scope = json.loads(
                    (root / folder / "catalog_scope.json").read_text(encoding="utf-8")
                )
                # Package scope mapping_status records implementation
                # maturity; matrix mapping_status records technical evidence.
                # They are separate dimensions and need not be identical.
                self.assertIn(
                    scope["mapping_status"],
                    {
                        "SOURCE_LISTED_NOT_TECHNICALLY_MAPPED",
                        "DOCUMENTATION_REFERENCED_ENGINE_IMPLEMENTATION_NOT_VERIFIED",
                        "OFFICIAL_TECHNICAL_EVIDENCE_FOUND",
                        "REPOSITORY_CONTRACT_ONLY",
                        "LIVE_INTEGRATION_VERIFIED",
                        "NO_PUBLIC_API_DOCUMENTED",
                        "PRODUCT_RETIRED_OR_MERGED",
                    },
                )
                for source in scope["official_sources"]:
                    self.assertTrue(source["url"].startswith("https://"))
                    self.assertTrue(source["source_owner"].strip())
                    self.assertTrue(
                        source.get("evidence", "").strip()
                        or source.get("evidence_status", "").strip()
                    )
                for source in mapping["official_technical_sources"]:
                    self.assertTrue(source["url"].startswith("https://"))
                    self.assertTrue(source["source_owner"].strip())
                    self.assertTrue(source["evidence"].strip())
                self.assertEqual(
                    index_by_folder[folder]["technical_mapping_status"],
                    mapping["mapping_status"],
                )
                self.assertIs(
                    index_by_folder[folder]["live_connection_verified"],
                    mapping["live_integration_verified"],
                )

    def test_official_technical_evidence_has_typed_and_domain_scoped_sources(self):
        import json
        from urllib.parse import urlparse

        root = product_catalog.INDEX_PATH.parent
        matrix = json.loads(
            (root / "product_engine_mapping_matrix.json").read_text(encoding="utf-8")
        )
        allowed_types = {
            "REST_API_REFERENCE",
            "REST_API_RESOURCE_REFERENCE",
            "API_TECHNICAL_DOCUMENTATION",
            "SDK_OR_PLATFORM_REFERENCE",
            "OFFICIAL_TECHNICAL_GUIDE",
        }
        allowed_roles = {
            "PRIMARY_TECHNICAL_REFERENCE",
            "SUPPORTING_TECHNICAL_REFERENCE",
            "RESOURCE_METHOD_REFERENCE",
            "RESOURCE_REFERENCE",
        }
        allowed_implementation_statuses = {
            "DOCUMENTATION_ONLY_NO_RUNTIME_ADAPTER_CLAIMED",
            "INJECTED_ADAPTER_IMPLEMENTED_NOT_LIVE_VERIFIED",
            "LIMITED_ADAPTER_OFFLINE_TESTED_NOT_LIVE_VERIFIED",
            "ADAPTER_CONTRACT_ONLY_HANDLER_NOT_CONFIGURED",
        }
        google_controlled_hosts = {
            "developers.google.com", "docs.cloud.google.com", "cloud.google.com",
            "firebase.google.com", "ai.google.dev", "aistudio.google.com",
            "support.google.com", "developer.android.com", "developer.chrome.com",
            "developers.home.google.com", "source.android.com",
        }
        google_ecosystem_project_hosts = {"api.flutter.dev", "docs.flutter.dev", "www.tensorflow.org"}
        official_rows = [
            row for row in matrix["packages"]
            if row["mapping_status"] == "OFFICIAL_TECHNICAL_EVIDENCE_FOUND"
        ]
        self.assertEqual(len(official_rows), 135)
        implementation_counts = {}
        for row in official_rows:
            status = row.get("engine_implementation_status")
            self.assertIn(status, allowed_implementation_statuses)
            implementation_counts[status] = implementation_counts.get(status, 0) + 1
            self.assertIs(row["live_integration_verified"], False)
        self.assertEqual(implementation_counts, {
            "DOCUMENTATION_ONLY_NO_RUNTIME_ADAPTER_CLAIMED": 132,
            "INJECTED_ADAPTER_IMPLEMENTED_NOT_LIVE_VERIFIED": 1,
            "LIMITED_ADAPTER_OFFLINE_TESTED_NOT_LIVE_VERIFIED": 1,
            "ADAPTER_CONTRACT_ONLY_HANDLER_NOT_CONFIGURED": 1,
        })
        for row in official_rows:
            with self.subTest(package=row["package"]):
                self.assertEqual(
                    row.get("capability_scope"),
                    "DOCUMENTATION_BACKED_SCOPE_ONLY",
                )
                for source in row["official_technical_sources"]:
                    parsed = urlparse(source["url"])
                    self.assertEqual(parsed.scheme, "https")
                    self.assertTrue(source["source_owner"].strip())
                    self.assertIn(source.get("evidence_type"), allowed_types)
                    self.assertIn(source.get("evidence_role"), allowed_roles)
                    self.assertEqual(source.get("source_domain"), parsed.hostname)
                    expected_domain_class = (
                        "GOOGLE_CONTROLLED_DOMAIN"
                        if parsed.hostname in google_controlled_hosts
                        else "GOOGLE_ECOSYSTEM_PROJECT_DOMAIN"
                        if parsed.hostname in google_ecosystem_project_hosts
                        else None
                    )
                    self.assertEqual(source.get("source_domain_class"), expected_domain_class)
                    self.assertTrue(source["evidence"].strip())


if __name__ == "__main__":
    unittest.main()
