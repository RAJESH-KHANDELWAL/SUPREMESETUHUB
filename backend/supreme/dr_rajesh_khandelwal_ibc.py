"""👑 DR RAJESH KHANDELWAL IBC 👑 identity registry metadata; IDs are internal SUPREME registry IDs, not third-party platform IDs."""
from copy import deepcopy

from .supreme_ecosystem.brand_identity import DR_RAJESH_KHANDELWAL_IBC_BRAND
IDENTITY = {
    "slug": "dr_rajesh_khandelwal_ibc",
    "display_name": "👑 DR RAJESH KHANDELWAL IBC 👑",
    "brand_icons": {"left": "👑", "right": "👑"},
    "tagline_icons": {
        "global_business_coach": {"left": "🌍", "right": "🌍"},
        "independent_business_consultant": {"left": "🧠", "right": "🧠"},
    },
    "username": "DRRAJESHKHANDELWALIBC",
    "domain_name": "drrajeshkhandelwalibc.com",
    "domain_status": "CONFIGURED_METADATA_UNVERIFIED",
    "user_id": "supreme-user-dr_rajesh_khandelwal_ibc",
    "company_id": "supreme-company-khandelwal-group",
    "business_id": "supreme-business-khandelwal-group",
    "profile_id": "supreme-profile-dr_rajesh_khandelwal_ibc",
    "page_id": "supreme-page-dr_rajesh_khandelwal_ibc",
    "channel_id": "supreme-channel-dr_rajesh_khandelwal_ibc",
    "community_id": "supreme-community-dr_rajesh_khandelwal_ibc",
    "group_id": "supreme-group-dr_rajesh_khandelwal_ibc",
    "scope": "SUPREME",
    "status": "INTERNAL_REGISTRY_ID_ASSIGNED_EXTERNAL_IDS_UNVERIFIED",
    "tagline": "🌍 GLOBAL BUSINESS COACH 🌍 | 🧠 INDEPENDENT BUSINESS CONSULTANT 🧠",
}


IDENTITY.update(DR_RAJESH_KHANDELWAL_IBC_BRAND)
IDENTITY["domain_name"] = "drrajeshkhandelwalibc.com"


def get_identity() -> dict:
    return deepcopy(IDENTITY)
