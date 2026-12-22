"""Tests for the Google catalog relational database adapter contract."""
import unittest
from .manager import GoogleCatalogDatabaseRepository, GOOGLE_CATALOG_SCHEMA
class Adapter:
 def __init__(self): self.rows={}
 def upsert_catalog_snapshot(self,provider,snapshot_id,schema,batch): self.rows[snapshot_id]=batch; return {"stored":True}
 def get_catalog_snapshot(self,provider,snapshot_id): return self.rows.get(snapshot_id)
 def list_catalog_snapshots(self,provider): return list(self.rows)
class Tests(unittest.TestCase):
 def test_schema_and_round_trip(self):
  a=Adapter(); r=GoogleCatalogDatabaseRepository(a); self.assertIn("google_products",GOOGLE_CATALOG_SCHEMA["tables"])
  batch={"provider":"GOOGLE","ready_for_storage":True,"validation_errors":[]}
  self.assertTrue(r.save_snapshot("one",batch)["stored"]); self.assertEqual(r.get_snapshot("one"),batch)
 def test_invalid_batch_rejected(self):
  with self.assertRaises(ValueError): GoogleCatalogDatabaseRepository(Adapter()).save_snapshot("bad",{"provider":"GOOGLE","ready_for_storage":False})
if __name__=="__main__": unittest.main()
