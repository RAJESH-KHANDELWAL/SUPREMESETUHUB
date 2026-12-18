"""Stable API facade for individual adult content distribution licensing."""
from .service import IndividualModuleService

MODULE_ID = "individual_adult_content_distribution_licensing"

class IndividualModuleAPI:
    module_id = MODULE_ID

    def __init__(self, service=None):
        self.service = service or IndividualModuleService()

    def describe(self):
        return {"module_id": self.module_id, "status": "scaffold", "service": self.service.describe()}
