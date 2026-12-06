"""Unit tests for the Google official-product Core scaffold generator."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

# Ensure the sibling generator is importable when pytest collects this file
# from the repository root.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from scaffold_google_official_products import REPO_ROOT, SOURCE_INDEX, class_name, render_files


class GoogleProductScaffoldTests(unittest.TestCase):
    def test_source_index_resolves_from_repository_root(self):
        self.assertEqual(
            SOURCE_INDEX.relative_to(REPO_ROOT).as_posix(),
            "backend/global_ecosystem/google_ecosystem/google_official_data/google_products_folder_index.json",
        )
        self.assertTrue(SOURCE_INDEX.is_file())

    def test_manifest_uses_canonical_product_identity_fields(self):
        files = render_files({"display_name": "Google Drive", "folder": "google_drive"})
        manifest = json.loads(files["product_manifest.json"])

        self.assertEqual(manifest["provider"], "Google")
        self.assertEqual(manifest["product_id"], "drive")
        self.assertEqual(manifest["product_name"], "Google Drive")
        self.assertEqual(manifest["core_package"], "google_drive_core_ecosystem")
        self.assertEqual(manifest["directory_membership"], "verified_in_snapshot")
        self.assertEqual(manifest["profile_status"], "pending_product_specific_official_source_verification")
        self.assertEqual(manifest["api_status"], "not_assessed")
        self.assertIs(manifest["live_connection_verified"], False)

    def test_generated_managers_are_metadata_only(self):
        files = render_files({"display_name": "Google Assistant", "folder": "google_assistant"})
        self.assertIn("GoogleAssistantCoreManager", files["manager.py"])
        self.assertIn("GoogleAssistantCoreManager", files["manager.php"])
        self.assertIn('"live_connection_verified": False', files["manager.py"])
        self.assertIn("'live_connection_verified' => false", files["manager.php"])

    def test_generated_managers_use_manifest_product_id_and_separate_package_id(self):
        files = render_files({"display_name": "Google Assistant", "folder": "google_assistant"})
        manifest = json.loads(files["product_manifest.json"])

        self.assertIn("PRODUCT_ID = 'assistant'", files["manager.py"])
        self.assertIn("PACKAGE_ID = 'GOOGLE-GOOGLE-ASSISTANT-CORE-ECOSYSTEM'", files["manager.py"])
        self.assertIn('PRODUCT_ID = "assistant"', files["manager.php"])
        self.assertIn('PACKAGE_ID = "GOOGLE-GOOGLE-ASSISTANT-CORE-ECOSYSTEM"', files["manager.php"])
        self.assertIn('"product_id": self.PRODUCT_ID', files["manager.py"])
        self.assertIn("'product_id' => self::PRODUCT_ID", files["manager.php"])
        self.assertEqual(manifest["product_id"], "assistant")

    def test_class_name_does_not_duplicate_google_prefix(self):
        self.assertEqual(class_name("Google Calendar"), "GoogleCalendarCoreManager")
        self.assertEqual(class_name("Android"), "GoogleAndroidCoreManager")

    def test_scaffold_returns_expected_files(self):
        files = render_files({"display_name": "Android", "folder": "android"})
        self.assertEqual(
            set(files),
            {"README.md", "product_manifest.json", "manager.py", "manager.php"},
        )


if __name__ == "__main__":
    unittest.main()
