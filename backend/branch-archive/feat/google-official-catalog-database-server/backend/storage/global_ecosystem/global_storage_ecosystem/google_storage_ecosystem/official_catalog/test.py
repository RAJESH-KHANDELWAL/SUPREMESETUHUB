"""Tests for Google official catalog snapshot persistence."""
import tempfile
import unittest
from pathlib import Path
from ..local_store import LocalJSONStore
from .manager import GoogleOfficialCatalogRepository

class GoogleOfficialCatalogRepositoryTest(unittest.TestCase):
    def test_saves_and_reads_source_attributed_snapshot(self):
        with tempfile.TemporaryDirectory() as directory:
            repository = GoogleOfficialCatalogRepository(LocalJSONStore(Path(directory)))
            snapshot = {"provider": "GOOGLE", "sources": [{"url": "https://about.google/products/"}], "counts": {"products": 1, "apis": 0}}
            repository.save("snapshot-2026-12-03", snapshot)
            self.assertEqual(repository.get("snapshot-2026-12-03"), snapshot)

    def test_rejects_non_google_snapshot(self):
        with tempfile.TemporaryDirectory() as directory:
            repository = GoogleOfficialCatalogRepository(LocalJSONStore(Path(directory)))
            with self.assertRaises(ValueError):
                repository.save("invalid", {"provider": "OTHER", "sources": [], "counts": {}})

if __name__ == "__main__":
    unittest.main()
