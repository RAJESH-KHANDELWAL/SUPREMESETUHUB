import importlib.util
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve()
for parent in ROOT.parents:
    if (parent / "backend" / "system" / "SOP.md").is_file():
        REPO = parent
        break
else:
    raise RuntimeError("Repository root not found")

CI_REL = Path("continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_system_intelligence_ecosystem/ci_system_intelligence_ecosystem.py")
spec = importlib.util.spec_from_file_location("daily_intelligence_ci", REPO / CI_REL)
ci = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = ci
spec.loader.exec_module(ci)

class DailyIntelligenceTests(unittest.TestCase):
    def test_headline_classification_is_non_empty_for_known_problem(self):
        self.assertIn("Jobs and income", ci.classify_headline("India unemployment and job losses rise"))

    def test_unrelated_headline_has_no_problem_tag(self):
        self.assertEqual([], ci.classify_headline("New telescope image released"))

    def test_rss_parser_extracts_source_links(self):
        sample = """<rss><channel><item><title>Sample headline</title><link>https://example.org/story</link><pubDate>Tue, 01 Dec 2026 00:00:00 GMT</pubDate></item></channel></rss>"""
        items = ci.parse_rss(sample)
        self.assertEqual("Sample headline", items[0]["title"])
        self.assertEqual("https://example.org/story", items[0]["url"])

    def test_rss_parser_handles_empty_feed(self):
        self.assertEqual([], ci.parse_rss("<rss><channel /></rss>"))

    def test_root_and_backend_ci_runners_are_identical(self):
        backend = REPO / "backend" / CI_REL
        self.assertEqual((REPO / CI_REL).read_bytes(), backend.read_bytes())

    def test_five_backend_layers_are_registered(self):
        self.assertEqual({"CORE", "API", "ENGINE", "DATABASE", "STORAGE"}, set(ci.LAYER_PATHS))

if __name__ == "__main__":
    unittest.main()
