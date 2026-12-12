"""Offline tests for Google Server Ecosystem contracts."""
import unittest
from types import SimpleNamespace
from .ecosystem_registry import ServerRegistry
from .ecosystem_service import ServerEcosystemService
class ServerEcosystemTests(unittest.TestCase):
    def test_registry(self):
        r=ServerRegistry(); x=SimpleNamespace(canonical_id="google-example"); r.register(x)
        self.assertIs(r.get("google-example"),x)
    def test_duplicate_rejected(self):
        r=ServerRegistry(); x=SimpleNamespace(canonical_id="x"); r.register(x)
        with self.assertRaises(ValueError): r.register(x)
    def test_no_live_deployment(self):
        self.assertFalse(ServerEcosystemService(ServerRegistry()).status()["live_deployment"])
if __name__ == "__main__": unittest.main()
