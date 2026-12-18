"""Read-only API service delegating to the canonical CORE taxonomy."""
from backend.core.global_ecosystem.global_core_ecosystem.global_education_learning_training_core_ecosystem.manager import get_manager
class EducationLearningTrainingAPIService:
    def __init__(self): self.core=get_manager()
    def status(self): return {**self.core.status(),"ecosystem":"GLOBAL EDUCATION LEARNING TRAINING API ECOSYSTEM","api_status":"READY","layer":"GLOBAL_API","core_source":"GLOBAL EDUCATION LEARNING TRAINING CORE ECOSYSTEM","execution_enabled":False}
    def domains(self): return self.core.list_domains()
    def domain(self,domain_id): return self.core.get_domain(domain_id)
    def subdomains(self,domain_id=None): return self.core.list_subdomains(domain_id)
    def subdomain(self,subdomain_id): return self.core.get_subdomain(subdomain_id)
    def search(self,q): return self.core.search(q)
    def stages(self): return self.core.stages()
    def delivery_modes(self): return self.core.delivery_modes()
    def assessments(self): return self.core.assessments()
    def qualifications(self): return self.core.qualifications()
    def institutions(self): return self.core.institutions()
    def competencies(self): return self.core.competencies()
    def standards(self): return self.core.standards()
    def regions(self): return self.core.regional_frameworks()
    def alphabetical_index(self): return self.core.alphabetical_index()
    def summary(self): return self.core.catalog()["summary"]
