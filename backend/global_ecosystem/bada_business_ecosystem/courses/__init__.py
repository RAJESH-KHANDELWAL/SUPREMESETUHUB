"""Bada Business course and learning-program catalog.

Catalog membership does not establish current enrollment availability.
"""
from ..referrals import list_owner_referrals

COURSE_IDS = ("lfp_digital", "idea_to_ipo", "cash_growth_profit")


def list_courses() -> list[dict[str, str]]:
    """Return course/program records from the owner-only referral registry."""
    records = {record["id"]: record for record in list_owner_referrals()}
    return [records[course_id] for course_id in COURSE_IDS if course_id in records]


__all__ = ["COURSE_IDS", "list_courses"]
