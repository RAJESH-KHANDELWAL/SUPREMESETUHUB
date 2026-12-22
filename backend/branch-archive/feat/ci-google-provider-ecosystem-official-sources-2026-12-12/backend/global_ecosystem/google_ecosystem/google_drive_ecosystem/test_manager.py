import unittest
from manager import status
class ProductManagerContractTest(unittest.TestCase):
    def test_product_scaffold(self):
        result=status(); self.assertEqual(result["ecosystem"],"Google"); self.assertTrue(result["product"]); self.assertEqual(result["status"],"scaffolded"); self.assertIn("API",result["layers"])
if __name__=="__main__": unittest.main()
