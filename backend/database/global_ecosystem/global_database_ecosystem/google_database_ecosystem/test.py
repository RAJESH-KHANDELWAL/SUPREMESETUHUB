"""Offline contract tests for the Google DATABASE provider package."""
import unittest

from .manager import GoogleDatabaseManager


class GoogleDatabaseManagerTests(unittest.TestCase):
    def test_status_is_database_metadata_only(self):
        result = GoogleDatabaseManager().status()
        self.assertEqual(result["layer"], "DATABASE")
        self.assertEqual(result["provider_id"], "google")
        self.assertFalse(result["database_connection_verified"])
        self.assertFalse(result["query_execution_enabled"])
        self.assertFalse(result["migrations_enabled"])


if __name__ == "__main__":
    unittest.main()
