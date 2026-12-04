"""Tests for the read-only Google catalog server service."""
import unittest
from .manager import GoogleCatalogServerService
class Repository:
 def get_snapshot(self,key): return {"snapshot_id":key} if key=="known" else None
 def list_snapshots(self): return ["known"]
class Tests(unittest.TestCase):
 def test_read_only_listing_and_health(self):
  s=GoogleCatalogServerService(Repository()); self.assertTrue(s.status()["read_only"])
  self.assertEqual(s.list_snapshots()["count"],1); self.assertTrue(s.health()["repository_readable"])
  self.assertFalse(s.status()["http_server_started"])
 def test_not_found(self): self.assertEqual(GoogleCatalogServerService(Repository()).get_snapshot("missing")["error"],"SNAPSHOT_NOT_FOUND")
if __name__=="__main__": unittest.main()
