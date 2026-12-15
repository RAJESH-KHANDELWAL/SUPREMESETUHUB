"""Offline tests for Google Cloud Ecosystem contracts."""
import unittest
from types import SimpleNamespace
from .ecosystem_registry import CloudRegistry
from .ecosystem_service import CloudEcosystemService
class CloudEcosystemTests(unittest.TestCase):
    def test_registry(self):
        r=CloudRegistry(); x=SimpleNamespace(canonical_id="cloud-example"); r.register(x)
        self.assertIs(r.get("cloud-example"),x)
    def test_duplicate_rejected(self):
        r=CloudRegistry(); x=SimpleNamespace(canonical_id="x"); r.register(x)
        with self.assertRaises(ValueError): r.register(x)
    def test_no_live_provisioning(self):
        self.assertFalse(CloudEcosystemService(CloudRegistry()).status()["live_provisioning"])
if __name__ == "__main__": unittest.main()
