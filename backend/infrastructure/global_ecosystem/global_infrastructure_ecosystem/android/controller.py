"""Read-only controller for Android infrastructure metadata."""
from .service import AndroidService


class AndroidController:
    def __init__(self):
        self.service = AndroidService()

    def status(self) -> dict:
        return self.service.status()
