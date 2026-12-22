"""SUPREME ECOSYSTEM identity metadata for 👑 DR RAJESH KHANDELWAL IBC 👑; no credentials stored."""
from copy import deepcopy

from .brand_identity import DR_RAJESH_KHANDELWAL_IBC_BRAND
IDENTITY = {
    "slug": "dr_rajesh_khandelwal_ibc",
    "display_name": "👑 DR RAJESH KHANDELWAL IBC 👑",
    "brand_icons": {"left": "👑", "right": "👑"},
    "tagline_icons": {
        "global_business_coach": {"left": "🌍", "right": "🌍"},
        "independent_business_consultant": {"left": "🧠", "right": "🧠"},
    },
    "username": "DRRAJESHKHANDELWALIBC",
    "domain_name": "DRRAJESHKHANDELWALIBC.COM",
    "gmail_id_name": "DRRAJESHKHANDELWALIBC@GMAIL.COM",
    "scope": "SUPREME_ECOSYSTEM",
    "status": "REGISTERED_METADATA",
    "tagline": "🌍 GLOBAL BUSINESS COACH 🌍 | 🧠 INDEPENDENT BUSINESS CONSULTANT 🧠",
}


IDENTITY.update(DR_RAJESH_KHANDELWAL_IBC_BRAND)


def get_identity() -> dict:
    return deepcopy(IDENTITY)
