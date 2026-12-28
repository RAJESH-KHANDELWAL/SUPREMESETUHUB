"""Unified Bada Business platform catalog."""
from ..referrals import REFERRAL_OWNER, REFERRAL_CODE, list_owner_referrals
from ..courses import list_courses
from ..events import list_events
from ..products import list_products


def get_platform_catalog() -> dict:
    """Return the owner catalog without duplicating referral URL definitions."""
    return {
        "owner": REFERRAL_OWNER,
        "referral_code": REFERRAL_CODE,
        "links": list_owner_referrals(),
        "courses": list_courses(),
        "events": list_events(),
        "products": list_products(),
    }


__all__ = ["get_platform_catalog"]
