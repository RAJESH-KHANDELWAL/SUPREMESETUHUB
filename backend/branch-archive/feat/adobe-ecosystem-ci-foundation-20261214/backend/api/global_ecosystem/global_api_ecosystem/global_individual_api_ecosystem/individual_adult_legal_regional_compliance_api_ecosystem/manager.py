"""Stable API facade for individual adult legal regional compliance."""
from .service import IndividualModuleService

MODULE_ID = "individual_adult_legal_regional_compliance"

class IndividualModuleAPI:
    module_id = MODULE_ID

    def __init__(self, service=None):
        self.service = service or IndividualModuleService()

    def describe(self):
        return {"module_id": self.module_id, "status": "scaffold", "service": self.service.describe()}
