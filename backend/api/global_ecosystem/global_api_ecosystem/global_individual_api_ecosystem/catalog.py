"""Canonical API-side inventory for the Global Individual ecosystem.

The API catalog mirrors the 29 registered Individual Core domains by slug.
It records metadata only; it does not claim provider connectivity or authorization.
"""
from __future__ import annotations

from copy import deepcopy

_API_SLUGS = [
    "global_individual_services",
    "india_individual_services",
    "individual_account_access",
    "individual_adult_age_verification",
    "individual_adult_content_creator",
    "individual_adult_content_distribution_licensing",
    "individual_adult_content_production_studio",
    "individual_adult_entertainment_platforms",
    "individual_adult_legal_regional_compliance",
    "individual_adult_live_streaming",
    "individual_adult_moderation_safety_takedown",
    "individual_adult_payments_payouts",
    "individual_adult_performer_rights_consent",
    "individual_adult_privacy_security",
    "individual_adult_subscription_membership",
    "individual_cloud_storage",
    "individual_communication_social",
    "individual_dating_relationships",
    "individual_documents_digital_locker",
    "individual_education_learning",
    "individual_identity_profile",
    "individual_intimacy_relationship_coaching",
    "individual_kyc_verification",
    "individual_privacy_security",
    "individual_professional_freelancer",
    "individual_service_tiers_normal_to_supreme",
    "individual_sexual_wellness_education",
    "individual_wallet_finance",
    "individual_wellness_health_resources"
]

API_MODULES = tuple(
    {
        "module_id": f"{slug.upper().replace('_', '-')}-API-ECOSYSTEM",
        "name": slug.replace("_", " ").title(),
        "api_folder": f"{slug}_api_ecosystem",
        "core_folder": f"{slug}_core_ecosystem",
        "status": "API_SCAFFOLD_NOT_LIVE_VERIFIED",
        "connected": False,
    }
    for slug in _API_SLUGS
)

def get_catalog():
    return {
        "ecosystem_id": "GLOBAL-INDIVIDUAL-API-ECOSYSTEM",
        "name": "GLOBAL INDIVIDUAL API ECOSYSTEM",
        "parent_id": "GLOBAL-API-ECOSYSTEM",
        "core_ref": "backend/core/global_ecosystem/global_core_ecosystem/global_individual_core_ecosystem",
        "status": "REGISTERED_METADATA_ONLY",
        "module_count": len(API_MODULES),
        "connected": False,
        "live_api_calls": 0,
        "modules": [dict(item) for item in API_MODULES],
    }

def get_modules():
    return [dict(item) for item in API_MODULES]

def get_module(module_id: str):
    needle = module_id.strip().casefold()
    for item in API_MODULES:
        if needle in {item["module_id"].casefold(), item["api_folder"].casefold()}:
            return dict(item)
    return None
