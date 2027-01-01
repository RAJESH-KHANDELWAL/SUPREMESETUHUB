"""Local route resolution tests; no network or credentials required."""
import unittest
from backend.supreme.system_connection_router import load_registry, resolve_connection

class ConnectionRouterTest(unittest.TestCase):
    def test_all_routes(self):
        registry = load_registry()
        pairs = {(e["source"], e["target"]) for e in registry["edges"]}
        self.assertEqual(len(pairs), 42)
        for edge in registry["edges"]:
            a, b = edge["source"], edge["target"]
            self.assertIn((b, a), pairs)
            direct = resolve_connection(a, b)
            self.assertEqual(direct["routes"], [[a, b]])
            self.assertFalse(direct["authorized"])
            self.assertFalse(direct["live"])
            hybrid = resolve_connection(a, b, "HYBRID")
            self.assertEqual(len(hybrid["routes"]), 2 if edge["indirect_via"] else 1)
            if edge["indirect_via"]:
                self.assertEqual(resolve_connection(a, b, "INDIRECT")["routes"], [[a, edge["indirect_via"], b]])
            else:
                with self.assertRaises(ValueError):
                    resolve_connection(a, b, "INDIRECT")

    def test_unknown_pair(self):
        with self.assertRaises(ValueError):
            resolve_connection("UNKNOWN", "UNKNOWN")

if __name__ == "__main__":
    unittest.main()
