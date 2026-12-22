"""Tests for integrity-protected Google catalog snapshots."""
import tempfile, unittest
from pathlib import Path
from ..local_store import LocalJSONStore
from .manager import GoogleOfficialCatalogRepository
class Tests(unittest.TestCase):
 def test_round_trip_and_checksum(self):
  with tempfile.TemporaryDirectory() as d:
   r=GoogleOfficialCatalogRepository(LocalJSONStore(Path(d)))
   x={"provider":"GOOGLE","sources":[{"url":"https://about.google/products/"}],"counts":{"products":1},"ready_for_storage":True}
   r.save("one",x); row=r.get("one"); self.assertEqual(row["payload"],x); self.assertEqual(len(row["payload_sha256"]),64)
 def test_rejects_non_google_and_invalid_batch(self):
  with tempfile.TemporaryDirectory() as d:
   r=GoogleOfficialCatalogRepository(LocalJSONStore(Path(d)))
   with self.assertRaises(ValueError): r.save("bad",{"provider":"OTHER","sources":[],"counts":{}})
   with self.assertRaises(ValueError): r.save("bad2",{"provider":"GOOGLE","sources":[],"counts":{},"validation_errors":["bad"]})
if __name__=="__main__": unittest.main()
