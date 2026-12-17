"""CORE domain service for india individual services."""
MODULE_ID = "india_individual_services"

class CoreService:
    def describe(self):
        return {"module_id": MODULE_ID, "status": "scaffold", "external_integrations": False}
