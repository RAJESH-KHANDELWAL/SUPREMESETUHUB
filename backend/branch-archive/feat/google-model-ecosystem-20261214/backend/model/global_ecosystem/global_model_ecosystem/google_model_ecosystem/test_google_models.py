"""Tests for shared Google provider model contracts."""
import unittest
from .models import GoogleProviderReference


class GoogleProviderReferenceTests(unittest.TestCase):
    def test_valid_reference(self):
        value = GoogleProviderReference(project_id="demo-project", region="asia-south1").validate()
        self.assertEqual(value.environment, "development")

    def test_rejects_blank_project(self):
        with self.assertRaises(ValueError):
            GoogleProviderReference(project_id=" ").validate()

    def test_rejects_unknown_environment(self):
        with self.assertRaises(ValueError):
            GoogleProviderReference(environment="prod").validate()


if __name__ == "__main__":
    unittest.main()
