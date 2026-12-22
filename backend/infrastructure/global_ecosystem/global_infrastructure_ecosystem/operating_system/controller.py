"""Read-only controller for OS infrastructure metadata."""
from .service import OSService


class OSController:
    def __init__(self):
        self.service = OSService()

    def status(self) -> dict:
        return self.service.status()
