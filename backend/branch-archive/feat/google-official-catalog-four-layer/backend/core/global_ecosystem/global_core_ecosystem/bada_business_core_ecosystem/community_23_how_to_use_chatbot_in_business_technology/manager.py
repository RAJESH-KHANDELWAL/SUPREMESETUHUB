"""Dedicated CORE manager for Bada Business community course 23."""
from __future__ import annotations
from typing import Any
from ..manager import BadaBusinessLinksCoreManager

LINK_ID = "community_23_how_to_use_chatbot_in_business_technology"
COURSE_ID = 23
COURSE_URL = "https://badabusinesscommunity.akamai.net.in/new-courses/23"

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
