"""Read-only course lookup shared by registry-backed course packages."""
from typing import Any

from .manager import BadaBusinessLinksCoreManager


class RegistryCourseManager:
    link_id: str

    def __init__(self, catalogue: BadaBusinessLinksCoreManager | None = None):
        self.catalogue = catalogue if catalogue is not None else BadaBusinessLinksCoreManager()

    def get_course(self) -> dict[str, Any] | None:
        return self.catalogue.get_link(self.link_id)

    def status(self) -> dict[str, Any]:
        course = self.get_course()
        return {
            "success": course is not None,
            "link_id": self.link_id,
            "course_id": course["course_id"] if course else None,
            "course_url": course["url"] if course else None,
            "available_in_registry": course is not None,
            "mode": "READ_ONLY",
        }
