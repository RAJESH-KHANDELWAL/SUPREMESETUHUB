import unittest
from .manager import GoogleOfficialCatalogEngine
class Tests(unittest.TestCase):
 def test_ready(self):
  x=GoogleOfficialCatalogEngine().prepare_batch([{"product_id":"google:drive","source_url":"https://about.google/products/"}],[{"api_id":"drive:v3","source_url":"https://www.googleapis.com/discovery/v1/apis"}]); self.assertTrue(x["ready_for_storage"])
if __name__=="__main__": unittest.main()
