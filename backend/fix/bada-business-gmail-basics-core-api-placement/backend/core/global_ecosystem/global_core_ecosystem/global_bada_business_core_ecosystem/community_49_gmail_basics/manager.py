"""CORE read-only manager for Bada Business Community GMAIL BASICS."""
from __future__ import annotations
from typing import Any

from ..manager import get_link_by_id

LINK_ID = "community_49_gmail_basics"
COURSE_ID = 49
COURSE_URL = "https://badabusinesscommunity.akamai.net.in/new-courses/49"

def get_course() -> dict[str, Any] | None:
    """Read the canonical course link through the parent CORE catalogue."""
    return get_link_by_id(LINK_ID)

def status() -> dict[str, Any]:
    course = get_course()
    return {
        "success": course is not None,
        "ecosystem_id": "GLOBAL_BADA_BUSINESS_CORE_ECOSYSTEM",
        "course": "GMAIL BASICS",
        "course_id": COURSE_ID,
        "link_id": LINK_ID,
        "url": course.get("url") if course else None,
        "mode": "READ_ONLY_LINK_METADATA",
        "content_downloaded": False,
        "live_access_verified": False,
    }
