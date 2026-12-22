"""Read-only controller for iOS infrastructure metadata."""
from .service import IOSService


class IOSController:
    def __init__(self):
        self.service = IOSService()

    def status(self) -> dict:
        return self.service.status()
