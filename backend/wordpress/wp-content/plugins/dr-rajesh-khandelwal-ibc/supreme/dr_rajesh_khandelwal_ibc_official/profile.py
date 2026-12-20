"""Independent profile data and stable identifier helpers for DR RAJESH KHANDELWAL IBC OFFICIAL.

This module deliberately does not import or inherit the separate IBC profile.
Use a persistent storage adapter to save generated IDs once; do not regenerate
identifiers on every request.
"""
from __future__ import annotations

from copy import deepcopy
from uuid import uuid4

PROFILE_KEY = "dr_rajesh_khandelwal_ibc_official"
DISPLAY_NAME = "👑 DR RAJESH KHANDELWAL IBC OFFICIAL 👑"
USERNAME = "DRRAJESHKHANDELWALIBCOFFICIAL"
PROFESSIONAL_TITLES = ("GLOBAL BUSINESS ADVISOR", "FOUNDER & CEO")
FIELD_LIMITS = {"bio": 280, "description": 1000, "about": 2000}

PROFILE_DATA = {
  "schema_version": "1.0.0",
  "profile_key": "dr_rajesh_khandelwal_ibc_official",
  "identity_type": "independent_public_official_profile",
  "display_name": "👑 DR RAJESH KHANDELWAL IBC OFFICIAL 👑",
  "username": "DRRAJESHKHANDELWALIBCOFFICIAL",
  "identity_separation": {
    "independent": True,
    "must_not_merge_with": [
      "dr_rajesh_khandelwal_ibc"
    ],
    "rule": "This profile owns its own content, identifiers, links, settings and records. Never inherit or copy the first IBC profile's roles, tagline, keywords, links or profile data."
  },
  "professional_tagline": "GLOBAL BUSINESS ADVISOR • FOUNDER & CEO",
  "bio": "🌍 GLOBAL BUSINESS ADVISOR 🌍 | 🏢 FOUNDER & CEO 🏢 | 📈 BUSINESS 📈 | ♟️ STRATEGY ♟️ | 💹 INVESTMENT 💹 | 🤝 COLLABORATION 🤝 | 🔗 PARTNERSHIP 🔗 | 🇮🇳 BHARAT 🌏 GLOBAL WORLD | 📩 OPEN FOR DMs 📩",
  "description": "DR RAJESH KHANDELWAL IBC OFFICIAL is the official public identity for global business advisory, leadership, entrepreneurship and founder-led initiatives. Focus: practical business understanding, strategic guidance, growth thinking, technology-enabled opportunities and connecting Bharat with the global world. Official profile updates, professional information and verified links belong to this profile only.",
  "about": "Welcome to the official profile of DR RAJESH KHANDELWAL IBC.\n\nThis profile represents the public-facing official identity of DR RAJESH KHANDELWAL IBC OFFICIAL, focused on GLOBAL BUSINESS ADVISOR and FOUNDER & CEO positioning.\n\nPURPOSE\nTo share business-focused knowledge, strategic perspectives, founder-led initiatives and opportunities that connect Bharat with the global world.\n\nFOCUS AREAS\n• Global business advisory and business strategy\n• Entrepreneurship, leadership and founder-led initiatives\n• Business growth, planning and development\n• Digital presence, AI and technology-enabled business opportunities\n• Bharat-to-global business vision and collaboration\n\nPROFILE BOUNDARY\nThis is an independent OFFICIAL profile. It does not represent or absorb the separate DR RAJESH KHANDELWAL IBC profile, its coaching identity, consulting identity, real-estate coaching or relationship and intimacy coaching services. Those belong only to their own profile.\n\nUse the official links listed on this profile for contact and further information. Information and services are subject to confirmation through the relevant official channel.",
  "brand_taglines": [
    "GLOBAL BUSINESS ADVISOR",
    "FOUNDER & CEO",
    "Empowering Your Global Vision 2026",
    "Bharat • Global World",
    "Building Business Connections Beyond Borders"
  ],
  "professional_titles": [
    "GLOBAL BUSINESS ADVISOR",
    "FOUNDER & CEO"
  ],
  "categories": [
    "Business Advisory",
    "Global Business",
    "Entrepreneurship",
    "Business Strategy",
    "Leadership",
    "Founder & CEO"
  ],
  "specializations": [
    "Business advisory",
    "Business strategy and planning",
    "Entrepreneurship and leadership",
    "Business growth and development",
    "Digital and technology-enabled business opportunities",
    "Bharat and global business connections"
  ],
  "search_keywords": [
    "DR RAJESH KHANDELWAL IBC OFFICIAL",
    "DR RAJESH KHANDELWAL OFFICIAL",
    "GLOBAL BUSINESS ADVISOR",
    "FOUNDER AND CEO",
    "BUSINESS ADVISOR",
    "GLOBAL BUSINESS",
    "BUSINESS STRATEGY",
    "BUSINESS GROWTH",
    "ENTREPRENEURSHIP",
    "ENTREPRENEUR",
    "BUSINESS LEADERSHIP",
    "FOUNDER",
    "CEO",
    "STARTUP",
    "SMALL BUSINESS",
    "MEDIUM BUSINESS",
    "LARGE BUSINESS",
    "BUSINESS DEVELOPMENT",
    "BUSINESS PLANNING",
    "GLOBAL ENTREPRENEURSHIP",
    "INTERNATIONAL BUSINESS",
    "BHARAT BUSINESS",
    "INDIA BUSINESS",
    "GLOBAL MARKET",
    "BUSINESS NETWORK",
    "BUSINESS OPPORTUNITY",
    "AI IN BUSINESS",
    "ARTIFICIAL INTELLIGENCE",
    "BUSINESS AUTOMATION",
    "DIGITAL BUSINESS",
    "TECHNOLOGY FOR BUSINESS",
    "GLOBAL VISION",
    "BUSINESS COLLABORATION"
  ],
  "links": {
    "website": "https://drrajeshkhandelwalibc.com/global-business-ecosystem",
    "whatsapp": "https://wa.me/917611967229",
    "instagram": "https://www.instagram.com/DRRAJESHKHANDELWALIBCOFFICIAL/",
    "facebook_page": None,
    "linkedin": None,
    "threads": None,
    "youtube": None
  },
  "contact": {
    "whatsapp": "+91 76119 67229",
    "contact_method": "WhatsApp",
    "calls": "Not specified as an official profile contact method"
  },
  "location": {
    "primary": "Bharat (India)",
    "service_area": [
      "Bharat",
      "Global World"
    ]
  },
  "languages": [
    "Hindi",
    "English"
  ],
  "appearance": {
    "primary_color": "Royal Blue",
    "accent_color": "Gold",
    "style": "Premium official identity"
  },
  "field_limits": {
    "bio_max_characters": 280,
    "description_max_characters": 1000,
    "about_max_characters": 2000
  },
  "identifiers": {
    "usr_id": {
      "value": None,
      "generation": "Generate once on first activation; persist permanently; never change when email/Gmail changes."
    },
    "profile_id": {
      "value": None,
      "generation": "Generate once for this OFFICIAL profile; persist permanently."
    },
    "account_id": {
      "value": None,
      "generation": "Generate once for this independent account; persist permanently."
    }
  },
  "account_settings": {
    "status": "ACTIVE",
    "profile_visibility": "PUBLIC",
    "email_change": "Allowed only after verification; must not change USR ID",
    "display_name_is_username": True
  },
  "data_policy": {
    "separate_storage_namespace": "dr_rajesh_khandelwal_ibc_official",
    "no_cross_profile_inheritance": True,
    "no_automatic_link_sharing": True,
    "no_role_or_keyword_mixing": True
  }
}

def get_profile() -> dict:
    """Return a defensive copy of this profile's independent data."""
    return deepcopy(PROFILE_DATA)


def generate_identity_ids() -> dict:
    """Generate IDs for first-time provisioning only.

    Persist the returned values in this profile's own database namespace.
    Callers must load existing values before generating replacements.
    """
    return {
        "usr_id": "USR-" + uuid4().hex.upper(),
        "profile_id": "PRF-" + uuid4().hex.upper(),
        "account_id": "ACC-" + uuid4().hex.upper(),
    }


def validate_profile() -> list[str]:
    """Return validation errors without modifying profile content."""
    errors = []
    if PROFILE_DATA["profile_key"] != PROFILE_KEY:
        errors.append("Profile key mismatch")
    if PROFILE_DATA["display_name"] != PROFILE_DATA["username"]:
        errors.append("Display name and username must match")
    if len(PROFILE_DATA["bio"]) > FIELD_LIMITS["bio"]:
        errors.append("Bio exceeds 280 characters")
    if len(PROFILE_DATA["description"]) > FIELD_LIMITS["description"]:
        errors.append("Description exceeds 1000 characters")
    if len(PROFILE_DATA["about"]) > FIELD_LIMITS["about"]:
        errors.append("About exceeds 2000 characters")
    if "dr_rajesh_khandelwal_ibc" not in PROFILE_DATA["identity_separation"]["must_not_merge_with"]:
        errors.append("Independent-profile separation rule missing")
    return errors
