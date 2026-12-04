"""Tests for integrity-protected Google catalog snapshots."""
import tempfile
import unittest
from pathlib import Path

from ..local_store import LocalJSONStore
from .manager import GoogleOfficialCatalogRepository


class GoogleOfficialCatalogRepositoryTest(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.repository = GoogleOfficialCatalogRepository(
            LocalJSONStore(Path(self.temp_dir.name))
        )

    def test_round_trip_and_checksum(self):
        snapshot = {
            "provider": "GOOGLE",
            "sources": [{"url": "https://about.google/products/"}],
            "counts": {"products": 1},
            "ready_for_storage": True,
        }
        self.repository.save("snapshot-one", snapshot)
        row = self.repository.get("snapshot-one")
        self.assertEqual(row["payload"], snapshot)
        self.assertEqual(len(row["payload_sha256"]), 64)

    def test_rejects_non_google_and_invalid_batches(self):
        with self.assertRaises(ValueError):
            self.repository.save(
                "wrong-provider", {"provider": "OTHER", "sources": [], "counts": {}}
            )
        with self.assertRaises(ValueError):
            self.repository.save(
                "invalid",
                {
                    "provider": "GOOGLE",
                    "sources": [{"url": "https://example.com"}],
                    "counts": {},
                    "validation_errors": ["invalid source"],
                },
            )

    def test_detects_tampered_snapshot(self):
        snapshot = {
            "provider": "GOOGLE",
            "sources": [{"url": "https://about.google/products/"}],
            "counts": {"products": 1},
        }
        self.repository.save("tamper-check", snapshot)
        stored = self.repository.store.get(
            GoogleOfficialCatalogRepository.NAMESPACE, "tamper-check"
        )
        stored["payload"]["counts"]["products"] = 2
        self.repository.store.put(
            GoogleOfficialCatalogRepository.NAMESPACE, "tamper-check", stored
        )
        with self.assertRaisesRegex(ValueError, "SNAPSHOT_CHECKSUM_MISMATCH"):
            self.repository.get("tamper-check")


if __name__ == "__main__":
    unittest.main()
