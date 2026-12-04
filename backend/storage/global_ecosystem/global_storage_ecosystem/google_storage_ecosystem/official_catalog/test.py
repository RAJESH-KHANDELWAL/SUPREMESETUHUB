"""Tests for versioned Google catalog snapshots."""
import tempfile,unittest
from pathlib import Path
from ..local_store import LocalJSONStore
from .manager import GoogleOfficialCatalogRepository
class Tests(unittest.TestCase):
 def test_round_trip(self):
  with tempfile.TemporaryDirectory() as d:
   r=GoogleOfficialCatalogRepository(LocalJSONStore(Path(d))); x={"provider":"GOOGLE","sources":[{"url":"https://about.google/products/"}],"counts":{"products":1}}; r.save("one",x); self.assertEqual(r.get("one")["payload"],x)
 def test_non_google_rejected(self):
  with tempfile.TemporaryDirectory() as d:
   r=GoogleOfficialCatalogRepository(LocalJSONStore(Path(d)))
   with self.assertRaises(ValueError): r.save("bad",{"provider":"OTHER","sources":[],"counts":{}})
if __name__=="__main__": unittest.main()
