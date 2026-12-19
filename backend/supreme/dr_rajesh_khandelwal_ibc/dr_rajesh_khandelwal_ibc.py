"""Canonical SUPREME identity module for 👑 DR RAJESH KHANDELWAL IBC 👑."""
from copy import deepcopy

from ..supreme_ecosystem.brand_identity import DR_RAJESH_KHANDELWAL_IBC_BRAND

IDENTITY = {
    "slug": "dr_rajesh_khandelwal_ibc",
    "user_id": "supreme-user-dr_rajesh_khandelwal_ibc",
    "company_id": "supreme-company-khandelwal-group",
    "business_id": "supreme-business-khandelwal-group",
    "profile_id": "supreme-profile-dr_rajesh_khandelwal_ibc",
    "page_id": "supreme-page-dr_rajesh_khandelwal_ibc",
    "channel_id": "supreme-channel-dr_rajesh_khandelwal_ibc",
    "community_id": "supreme-community-dr_rajesh_khandelwal_ibc",
    "group_id": "supreme-group-dr_rajesh_khandelwal_ibc",
    "domain_status": "CONFIGURED_METADATA_UNVERIFIED",
    "scope": "SUPREME",
    "status": "INTERNAL_REGISTRY_ID_ASSIGNED_EXTERNAL_IDS_UNVERIFIED",
}

IDENTITY.update(deepcopy(DR_RAJESH_KHANDELWAL_IBC_BRAND))
IDENTITY.update({
    "slug": "dr_rajesh_khandelwal_ibc",
    "domain_name": "drrajeshkhandelwalibc.com",
    "display_name": "👑 DR RAJESH KHANDELWAL IBC 👑",
    "brand_icons": {"left": "👑", "right": "👑"},
    "tagline": "🌍 GLOBAL BUSINESS COACH 🌍 | 🧠 INDEPENDENT BUSINESS CONSULTANT 🧠",
    "tagline_icons": {
        "global_business_coach": {"left": "🌍", "right": "🌍"},
        "independent_business_consultant": {"left": "🧠", "right": "🧠"},
    },
})

def get_identity() -> dict:
    """Return an isolated copy of the canonical identity registry."""
    return deepcopy(IDENTITY)
