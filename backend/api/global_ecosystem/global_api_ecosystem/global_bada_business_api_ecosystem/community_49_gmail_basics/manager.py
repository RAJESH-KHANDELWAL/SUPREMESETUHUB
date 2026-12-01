"""API-facing read-only facade for Bada Business Community GMAIL BASICS."""
from __future__ import annotations
from typing import Any

from backend.core.global_ecosystem.global_core_ecosystem.global_bada_business_core_ecosystem.community_49_gmail_basics.manager import (
    COURSE_ID,
    LINK_ID,
    get_course as core_get_course,
)

def get_course() -> dict[str, Any] | None:
    """Delegate course-link lookup to the canonical CORE package."""
    return core_get_course()

def status() -> dict[str, Any]:
    course = get_course()
    return {
        "success": course is not None,
        "ecosystem_id": "GLOBAL_BADA_BUSINESS_API_ECOSYSTEM",
        "data_owner": "GLOBAL_BADA_BUSINESS_CORE_ECOSYSTEM",
        "course": "GMAIL BASICS",
        "course_id": COURSE_ID,
        "link_id": LINK_ID,
        "url": course.get("url") if course else None,
        "api_status": "NOT_VERIFIED",
        "api_calls_performed": 0,
    }
