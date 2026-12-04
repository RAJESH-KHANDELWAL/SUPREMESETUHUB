import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from google_official_source_crawler import (
    CatalogueHTMLParser, fetch_api_discovery_all_pages,
    normalize_api_discovery, normalize_android_package_index, stable_id,
)
from google_official_inventory_audit import inspect_snapshot, inspect_layer, REQUIRED


class CrawlerTests(unittest.TestCase):
    def test_stable_id(self):
        self.assertEqual(stable_id("Google Cloud SQL"), "google-cloud-sql")

    def test_api_versions_are_not_products(self):
        source = {"items": [
            {"name": "drive", "version": "v3", "title": "Drive API", "preferred": True},
            {"name": "calendar", "version": "v3", "title": "Calendar API"}
        ]}
        result = normalize_api_discovery(source, "2026-12-04T00:00:00+00:00")
        self.assertEqual(result["normalized_api_version_records"], 2)
        self.assertEqual({x["entity_type"] for x in result["records"]}, {"api_version"})

    def test_android_package_index_namespaces_are_not_products(self):
        html = "<code>com.google.android.gms.auth</code><code>com.google.android.gms.maps.model</code><code>com.google.mlkit.vision</code>"
        result = normalize_android_package_index(html, "2026-12-04T00:00:00+00:00")
        self.assertEqual(result["record_count"], 3)
        self.assertEqual({r["entity_type"] for r in result["records"]}, {"java_package_namespace"})
        self.assertEqual(
            {r["package_namespace"] for r in result["records"]},
            {
                "com.google.android.gms.auth",
                "com.google.android.gms.maps.model",
                "com.google.mlkit.vision",
            },
        )
        self.assertNotIn("com.google.android.gms", {
            r["package_namespace"] for r in result["records"]
        })

    def test_snapshot_duplicate_count(self):
        with tempfile.TemporaryDirectory() as temp:
            p = Path(temp) / "snapshot.json"
            p.write_text(json.dumps({"records": [
                {"official_name": "Drive"}, {"official_name": "drive"}, {"official_name": "Maps"}
            ]}), encoding="utf-8")
            result = inspect_snapshot(p)
            self.assertEqual(result["records"], 3)
            self.assertEqual(result["unique_names"], 2)
            self.assertEqual(result["duplicate_name_count"], 1)

    def test_html_parser_uses_main_content_and_resolves_categories(self):
        parser = CatalogueHTMLParser()
        parser.feed("""
            <nav><a href="/outside">Outside link</a></nav>
            <main><h2>Cloud products</h2>
            <a href="/compute">Compute Engine</a></main>
        """)
        parser.close()
        self.assertEqual(parser.records, [{
            "name": "Compute Engine", "url": "/compute", "category": "Cloud products"
        }])

    def test_api_discovery_fetches_every_page(self):
        pages = [
            {"items": [{"name": "drive", "version": "v3"}], "nextPageToken": "next"},
            {"items": [{"name": "calendar", "version": "v3"}]},
        ]
        with patch("google_official_source_crawler.fetch_json", side_effect=pages) as mocked:
            items, tokens = fetch_api_discovery_all_pages()
        self.assertEqual([x["name"] for x in items], ["drive", "calendar"])
        self.assertEqual(tokens, ["next"])
        self.assertEqual(mocked.call_count, 2)

    def test_flat_package_contract_has_managers(self):
        self.assertIn("manager.py", REQUIRED)
        self.assertIn("manager.php", REQUIRED)
        self.assertIn("source_evidence.json", REQUIRED)


if __name__ == "__main__":
    unittest.main()
