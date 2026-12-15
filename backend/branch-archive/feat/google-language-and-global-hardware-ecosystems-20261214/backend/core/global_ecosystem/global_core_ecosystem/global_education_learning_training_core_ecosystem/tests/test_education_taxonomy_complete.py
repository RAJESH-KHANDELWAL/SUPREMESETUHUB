import unittest
from ..domain_catalog import list_domains, validate_domains
from ..subdomain_catalog import list_subdomains, get_subdomain
from ..taxonomy_service import get_taxonomy_summary, search_taxonomy
from ..manager import get_manager
class EducationTaxonomyCompleteTests(unittest.TestCase):
    def test_domain_and_subdomain_counts(self):
        self.assertEqual(len(list_domains()), 50)
        self.assertGreaterEqual(len(list_subdomains()), 200)
        self.assertTrue(validate_domains()["valid"])
    def test_subdomain_parent_links(self):
        ids={d["domain_id"] for d in list_domains()}
        self.assertTrue(all(x["domain_id"] in ids for x in list_subdomains()))
        self.assertIsNotNone(get_subdomain("school_education_01"))
    def test_search_and_summary(self):
        self.assertTrue(search_taxonomy("literacy"))
        self.assertEqual(get_taxonomy_summary()["domain_count"],50)
    def test_manager_contract(self):
        m=get_manager()
        self.assertEqual(m.status()["domain_count"],50)
        self.assertEqual(m.catalog()["layer"],"GLOBAL_CORE")
        self.assertTrue(m.stages())
        self.assertTrue(m.assessments())
    def test_framework_scope(self):
        s=get_manager().standards()
        self.assertIn("bharat_references",s)
        self.assertIn("usage_note",s)
if __name__ == "__main__": unittest.main()
