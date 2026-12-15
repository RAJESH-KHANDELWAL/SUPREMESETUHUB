import unittest
from ..service import EducationLearningTrainingAPIService
class EducationLearningTrainingAPITests(unittest.TestCase):
    def test_api_reads_core_taxonomy(self):
        service=EducationLearningTrainingAPIService()
        self.assertEqual(len(service.domains()),50)
        self.assertGreaterEqual(len(service.subdomains()),200)
    def test_search_and_summary(self):
        service=EducationLearningTrainingAPIService()
        self.assertTrue(service.search("literacy"))
        self.assertEqual(service.summary()["domain_count"],50)
    def test_reference_catalogues(self):
        service=EducationLearningTrainingAPIService()
        self.assertTrue(service.stages())
        self.assertTrue(service.assessments())
        self.assertTrue(service.alphabetical_index())
if __name__=="__main__": unittest.main()
