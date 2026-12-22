"""Operating-system infrastructure domain manager.

Owns OS inventory contracts and runtime metadata. It deliberately does not
probe hosts, execute commands, or perform remote administration.
"""
from .controller import OSController
from .model import OSResource


class OSInfrastructureManager:
    NAME = "OS INFRASTRUCTURE"
    VERSION = "1.0.0"

    def __init__(self, controller=None):
        self.controller = controller or OSController()

    def status(self) -> dict:
        return {
            **self.controller.status(),
            "manager": self.NAME,
            "version": self.VERSION,
            "resource_model": "OSResource",
        }

    @staticmethod
    def validate_resource(resource: OSResource) -> dict:
        if not resource.resource_id.strip():
            raise ValueError("OS resource_id is required")
        if not resource.family.strip():
            raise ValueError("OS family is required")
        return {"valid": True, "resource": resource.to_dict()}

    def health(self) -> dict:
        status = self.status()
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "READY" if status.get("status") == "STRUCTURE_READY" else "INCOMPLETE",
            "healthy": status.get("status") == "STRUCTURE_READY",
            "capabilities": {
                "os_inventory_contract": True,
                "runtime_metadata": True,
                "host_probing": False,
                "remote_management": False,
            },
        }


def get_manager():
    return OSInfrastructureManager()
