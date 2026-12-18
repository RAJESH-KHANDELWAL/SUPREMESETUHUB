"""Read-only API facade for Bada Business community course 23; remote API is unverified."""
from __future__ import annotations
from typing import Any
from ..manager import BadaBusinessLinksAPIManager

LINK_ID = "community_23_how_to_use_chatbot_in_business_technology"
COURSE_ID = 23
COURSE_URL = "https://badabusinesscommunity.akamai.net.in/new-courses/23"

class BadaBusinessAPICourseManager:
    def __init__(self, catalogue: BadaBusinessLinksAPIManager | None = None) -> None:
        self.catalogue = catalogue or BadaBusinessLinksAPIManager()

    def get_course(self) -> dict[str, Any] | None:
        return self.catalogue.get_link(LINK_ID)

    def status(self) -> dict[str, Any]:
        record = self.get_course()
        return {"success": record is not None, "link_id": LINK_ID,
                "course_id": COURSE_ID, "course_url": COURSE_URL,
                "available_in_registry": record is not None,
                "api_status": "NOT_VERIFIED", "api_calls_performed": 0}

def get_manager() -> BadaBusinessAPICourseManager:
    return BadaBusinessAPICourseManager()

__all__ = ["BadaBusinessAPICourseManager", "get_manager", "LINK_ID", "COURSE_ID", "COURSE_URL"]
