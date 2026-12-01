"""Dedicated CORE manager for Bada Business community course 162."""
from __future__ import annotations
from typing import Any
from ..manager import BadaBusinessLinksCoreManager

LINK_ID = "community_162_the_startup_launchpad_from_idea_to_impact"
COURSE_ID = 162
COURSE_URL = "https://badabusinesscommunity.akamai.net.in/new-courses/162"

class BadaBusinessCoreCourseManager:
    def __init__(self, catalogue: BadaBusinessLinksCoreManager | None = None) -> None:
        self.catalogue = catalogue or BadaBusinessLinksCoreManager()

    def get_course(self) -> dict[str, Any] | None:
        return self.catalogue.get_link(LINK_ID)

    def status(self) -> dict[str, Any]:
        record = self.get_course()
        return {"success": record is not None, "link_id": LINK_ID,
                "course_id": COURSE_ID, "course_url": COURSE_URL,
                "available_in_registry": record is not None, "mode": "READ_ONLY"}

def get_manager() -> BadaBusinessCoreCourseManager:
    return BadaBusinessCoreCourseManager()

__all__ = ["BadaBusinessCoreCourseManager", "get_manager", "LINK_ID", "COURSE_ID", "COURSE_URL"]
