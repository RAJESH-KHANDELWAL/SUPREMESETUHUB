"""Offline contract tests for engine ecosystem."""
import unittest
from types import SimpleNamespace
from .ecosystem_registry import EcosystemRegistry
from .ecosystem_service import EcosystemService
class EngineEcosystemTests(unittest.TestCase):
    def test_registry(self):
        r=EcosystemRegistry(); x=SimpleNamespace(canonical_id="google-example"); r.register(x)
        self.assertIs(r.get("google-example"),x)
    def test_duplicate_rejected(self):
        r=EcosystemRegistry(); x=SimpleNamespace(canonical_id="x"); r.register(x)
        with self.assertRaises(ValueError): r.register(x)
    def test_offline_status(self):
        s=EcosystemService(EcosystemRegistry()).status(); self.assertFalse(s["live_access"])
if __name__ == "__main__": unittest.main()
