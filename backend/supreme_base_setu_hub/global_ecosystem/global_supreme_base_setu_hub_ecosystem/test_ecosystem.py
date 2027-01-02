import unittest
from .work import SERVICES, plan_work
from .business import estimate
from .configuration import load_configuration

class EcosystemTest(unittest.TestCase):
    def test_plan(self):
        self.assertEqual(len(plan_work("Client", "Goal")), len(SERVICES))
    def test_estimate(self):
        self.assertEqual(estimate(SERVICES[0], 2, 100, "INR")["subtotal_minor"], 200)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            estimate(SERVICES[0], -1, 100, "INR")
    def test_configuration(self):
        self.assertEqual(load_configuration()["name"], "supreme_base_setu_hub")
