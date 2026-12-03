"""Public manager for Global Education Learning Training CORE."""
from .catalog import get_catalog
from .service import EducationDomainService
from .orchestrator import EducationCoreOrchestrator
class EducationLearningTrainingCoreManager:
    NAME="GLOBAL EDUCATION LEARNING TRAINING CORE ECOSYSTEM"
    ECOSYSTEM_ID="GLOBAL-EDUCATION-LEARNING-TRAINING-CORE-ECOSYSTEM"
    def __init__(self): self.service=EducationDomainService(); self.orchestrator=EducationCoreOrchestrator()
    def status(self): return self.service.status()
    def list_domains(self): return self.service.list_domains()
    def get_domain(self,domain_id): return self.service.get_domain(domain_id)
    def list_subdomains(self,domain_id=None): return self.service.list_subdomains(domain_id)
    def get_subdomain(self,subdomain_id): return self.service.get_subdomain(subdomain_id)
    def search(self,keyword): return self.service.search(keyword)
    def stages(self): return self.service.stages()
    def delivery_modes(self): return self.service.delivery_modes()
    def assessments(self): return self.service.assessments()
    def qualifications(self): return self.service.qualifications()
    def institutions(self): return self.service.institutions()
    def competencies(self): return self.service.competencies()
    def standards(self): return self.service.standards()
    def alphabetical_index(self): return self.service.alphabetical_index()
    def regional_frameworks(self): return self.service.regions()
    def get_regional_framework(self,region_id): return self.service.region(region_id)
    def dependency_map(self): return self.orchestrator.dependency_map()
    def health(self): return self.orchestrator.health()
    def catalog(self): return get_catalog()
def get_manager(): return EducationLearningTrainingCoreManager()
__all__=["EducationLearningTrainingCoreManager","get_manager"]
