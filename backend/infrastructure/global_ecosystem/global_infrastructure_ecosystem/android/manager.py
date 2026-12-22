"""Android infrastructure domain manager.

Owns Android device/runtime metadata contracts and integration boundaries.
It does not discover devices, install packages, or manage devices remotely.
"""
from .controller import AndroidController
from .model import AndroidResource


class AndroidInfrastructureManager:
    NAME = "ANDROID INFRASTRUCTURE"
    VERSION = "1.0.0"

    def __init__(self, controller=None):
        self.controller = controller or AndroidController()

    def status(self) -> dict:
        return {
            **self.controller.status(),
            "manager": self.NAME,
            "version": self.VERSION,
            "resource_model": "AndroidResource",
        }

    @staticmethod
    def validate_resource(resource: AndroidResource) -> dict:
        if not resource.resource_id.strip():
            raise ValueError("Android resource_id is required")
        if resource.platform.strip().lower() != "android":
            raise ValueError("Android resource platform must be Android")
        if resource.api_level is not None and resource.api_level < 1:
            raise ValueError("Android API level must be a positive integer")
        return {"valid": True, "resource": resource.to_dict()}

    def health(self) -> dict:
        status = self.status()
        return {
            "name": self.NAME,
            "version": self.VERSION,
            "status": "READY" if status.get("status") == "STRUCTURE_READY" else "INCOMPLETE",
            "healthy": status.get("status") == "STRUCTURE_READY",
            "capabilities": {
                "android_runtime_metadata": True,
                "device_inventory_contract": True,
                "device_discovery": False,
                "remote_management": False,
            },
        }


def get_manager():
    return AndroidInfrastructureManager()
