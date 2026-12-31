"""API view of read-only course records."""
from typing import Any

from backend.core.global_ecosystem.global_core_ecosystem.bada_business_core_ecosystem.links.course import RegistryCourseManager
from .manager import BadaBusinessLinksAPIManager


class RegistryAPICourseManager(RegistryCourseManager):
    def __init__(self, catalogue: BadaBusinessLinksAPIManager | None = None):
        self.catalogue = catalogue if catalogue is not None else BadaBusinessLinksAPIManager()

    def status(self) -> dict[str, Any]:
        return {**super().status(), "api_status": "NOT_VERIFIED", "api_calls_performed": 0}
