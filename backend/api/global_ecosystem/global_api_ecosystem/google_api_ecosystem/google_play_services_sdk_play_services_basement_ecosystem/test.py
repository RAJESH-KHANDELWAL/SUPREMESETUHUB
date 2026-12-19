"""Smoke tests for the metadata-only package contract."""
import json
import unittest
from pathlib import Path

class PackageContractTests(unittest.TestCase):
    def test_required_metadata_files_exist(self):
        root = Path(__file__).resolve().parent
        for name in ("official_metadata.json", "source_evidence.json", "lifecycle_status.json", "capabilities.json", "dependencies.json", "api_references.json", "availability.json"):
            self.assertTrue((root / name).is_file(), name)
    def test_json_files_parse(self):
        root = Path(__file__).resolve().parent
        for name in ("official_metadata.json", "source_evidence.json", "lifecycle_status.json", "capabilities.json", "dependencies.json", "api_references.json", "availability.json"):
            json.loads((root / name).read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
