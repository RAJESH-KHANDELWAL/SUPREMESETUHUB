"""iOS infrastructure domain manager.

Owns iOS platform metadata contracts. It does not discover devices,
install applications, sign builds, or manage devices remotely.
"""
from .controller import IOSController
from .model import IOSResource


class IOSInfrastructureManager:
    NAME = "IOS INFRASTRUCTURE"
    VERSION = "1.0.0"

    def __init__(self, controller=None):
        self.controller = controller or IOSController()

    def status(self) -> dict:
        return {
            **self.controller.status(),
            "manager": self.NAME,
            "version": self.VERSION,
            "resource_model": "IOSResource",
        }

    @staticmethod
    def validate_resource(resource: IOSResource) -> dict:
        if not resource.resource_id.strip():
            raise ValueError("iOS resource_id is required")
        if resource.platform.strip().lower() != "ios":
            raise ValueError("iOS resource platform must be iOS")
        return {"valid": True, "resource": resource.to_dict()}

    def health(self) -> dict:
        status = self.status()
        healthy = status.get("status") == "STRUCTURE_READY"
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "READY" if healthy else "INCOMPLETE",
            "healthy": healthy,
            "capabilities": {
                "ios_runtime_metadata": True,
                "device_inventory_contract": True,
                "device_discovery": False,
                "remote_management": False,
                "build_signing": False,
            },
        }


def get_manager():
    return IOSInfrastructureManager()
