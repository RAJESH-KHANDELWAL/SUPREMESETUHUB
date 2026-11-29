"""Business-facing sports services, work roles and operating models.

This catalogue defines service/work/business capability types. It deliberately
does not invent provider listings, prices, availability, events or live results.
"""
from __future__ import annotations

from copy import deepcopy
from typing import Any

CORE_ECOSYSTEM_ID = "GLOBAL_SPORTS_CORE"

SERVICE_DOMAINS = (
    {"id": "SPORTS_COACHING", "name": "Sports coaching and instruction"},
    {"id": "ATHLETE_TRAINING", "name": "Athlete training and performance"},
    {"id": "FITNESS_AND_CONDITIONING", "name": "Fitness and conditioning"},
    {"id": "SPORTS_ACADEMY_OPERATIONS", "name": "Sports academy operations"},
    {"id": "CLUB_AND_TEAM_OPERATIONS", "name": "Club and team operations"},
    {"id": "LEAGUE_AND_TOURNAMENT_OPERATIONS", "name": "League and tournament operations"},
    {"id": "SPORTS_VENUE_OPERATIONS", "name": "Sports venue and facility operations"},
    {"id": "SPORTS_EQUIPMENT_AND_RETAIL", "name": "Sports equipment and retail"},
    {"id": "SPORTS_MEDICINE_AND_REHABILITATION", "name": "Sports medicine and rehabilitation"},
    {"id": "SPORTS_NUTRITION_AND_WELLNESS", "name": "Sports nutrition and wellness"},
    {"id": "SPORTS_MEDIA_AND_CONTENT", "name": "Sports media and content"},
    {"id": "SPORTS_TECHNOLOGY_AND_ANALYTICS", "name": "Sports technology and analytics"},
    {"id": "SPORTS_EVENT_PRODUCTION", "name": "Sports event production"},
    {"id": "SPORTS_MARKETING_AND_SPONSORSHIP", "name": "Sports marketing and sponsorship"},
    {"id": "SPORTS_TRAVEL_AND_LOGISTICS", "name": "Sports travel and logistics"},
    {"id": "SPORTS_GOVERNANCE_AND_COMPLIANCE", "name": "Sports governance and compliance"},
    {"id": "COMMUNITY_AND_RECREATION", "name": "Community sport and recreation"},
    {"id": "ADAPTIVE_SPORTS_SUPPORT", "name": "Adaptive and inclusive sports support"},
)

WORK_ROLES = (
    {"id": "COACH", "name": "Coach"},
    {"id": "ASSISTANT_COACH", "name": "Assistant coach"},
    {"id": "SPORTS_INSTRUCTOR", "name": "Sports instructor"},
    {"id": "ATHLETE", "name": "Athlete / sportsperson"},
    {"id": "FITNESS_TRAINER", "name": "Fitness trainer"},
    {"id": "STRENGTH_CONDITIONING_COACH", "name": "Strength and conditioning coach"},
    {"id": "REFEREE_UMPIRE_OFFICIAL", "name": "Referee / umpire / technical official"},
    {"id": "SPORTS_ADMINISTRATOR", "name": "Sports administrator"},
    {"id": "TEAM_MANAGER", "name": "Team manager"},
    {"id": "EVENT_MANAGER", "name": "Sports event manager"},
    {"id": "VENUE_MANAGER", "name": "Sports venue manager"},
    {"id": "SPORTS_ANALYST", "name": "Sports analyst"},
    {"id": "SPORTS_PHYSIOTHERAPIST", "name": "Sports physiotherapist"},
    {"id": "SPORTS_DOCTOR", "name": "Sports medicine doctor"},
    {"id": "SPORTS_NUTRITIONIST", "name": "Sports nutritionist"},
    {"id": "EQUIPMENT_TECHNICIAN", "name": "Sports equipment technician"},
    {"id": "SPORTS_JOURNALIST", "name": "Sports journalist"},
    {"id": "BROADCAST_PRODUCER", "name": "Sports broadcast producer"},
    {"id": "SCOUT_TALENT_IDENTIFICATION", "name": "Talent scout / talent identification specialist"},
    {"id": "SPORTS_MARKETER", "name": "Sports marketer"},
)

BUSINESS_MODELS = (
    "B2C_COACHING_OR_TRAINING",
    "B2B_FACILITY_OR_EVENT_SERVICES",
    "B2B2C_LEAGUE_OR_ASSOCIATION",
    "MEMBERSHIP_OR_SUBSCRIPTION",
    "ACADEMY_OR_FRANCHISE",
    "EQUIPMENT_RETAIL_OR_ECOMMERCE",
    "MARKETPLACE_OR_BOOKING_PLATFORM",
    "SPONSORSHIP_AND_MEDIA_RIGHTS",
    "PUBLIC_OR_NONPROFIT_SPORTS_PROGRAMME",
    "COMMUNITY_RECREATION_PROGRAMME",
)

def get_catalog() -> dict[str, Any]:
    return {
        "ecosystem_id": "GLOBAL_SPORTS_SERVICE_WORK_BUSINESS",
        "layer": "global_bada_business_core_ecosystem",
        "depends_on": CORE_ECOSYSTEM_ID,
        "service_domains": deepcopy(list(SERVICE_DOMAINS)),
        "work_roles": deepcopy(list(WORK_ROLES)),
        "business_models": list(BUSINESS_MODELS),
        "provider_directory": [],
        "provider_directory_status": "NOT_POPULATED_NO_PROVIDER_VERIFICATION",
        "live_data_enabled": False,
        "source_policy": "provider_specific_records_require_official_source_and_verification",
    }
