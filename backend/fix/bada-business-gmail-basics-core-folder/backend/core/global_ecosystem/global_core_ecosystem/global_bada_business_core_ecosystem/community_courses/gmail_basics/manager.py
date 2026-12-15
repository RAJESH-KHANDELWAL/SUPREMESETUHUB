"""Read-only manager for the Bada Business GMAIL BASICS course link."""
from __future__ import annotations
from typing import Any

from backend.global_ecosystem.global_bada_business_ecosystem.links.link_registry import get_link

COURSE_LINK_ID = "community_49_gmail_basics"
COURSE_ID = 49

def get_course() -> dict[str, Any] | None:
    """Return the canonical course-link record; no course content is fetched."""
    return get_link(COURSE_LINK_ID)

def status() -> dict[str, Any]:
    course = get_course()
    return {
        "success": course is not None,
        "course": "GMAIL BASICS",
        "course_id": COURSE_ID,
        "link_id": COURSE_LINK_ID,
        "mode": "READ_ONLY_LINK_METADATA",
        "url": course.get("url") if course else None,
        "content_downloaded": False,
        "live_access_verified": False,
    }
