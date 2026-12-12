"""Aggregate manager for the CORE domain taxonomy packages."""
from importlib import import_module

DOMAIN_KEYS = [
    "human_person",
    "family_kinship",
    "social_community",
    "civil_society",
    "business_enterprise",
    "corporate_group",
    "government_public",
    "legal_judicial",
    "finance_banking",
    "insurance_risk",
    "tax_revenue",
    "education_learning",
    "research_science",
    "healthcare_medical",
    "employment_workforce",
    "real_estate_property",
    "commerce_marketplace",
    "supply_chain_procurement",
    "transport_logistics",
    "agriculture_food",
    "environment_climate",
    "energy_utilities",
    "engineering_infrastructure",
    "technology_digital",
    "ai_robotics",
    "telecommunications",
    "media_publishing",
    "intellectual_property",
    "identity_verification",
    "security_defence",
    "international_diplomacy",
    "culture_heritage",
    "sports_entertainment",
    "travel_tourism",
    "nonprofit_philanthropy",
    "events_activities"
]

def list_domains():
    records = []
    for key in DOMAIN_KEYS:
        suffix = "_relationships_ecosystem" if "CORE" == "API" else "_relationships_core_ecosystem"
        module = import_module(f".{key}{suffix}.manager", __package__)
        records.append(module.get_manager().status())
    return records

def status():
    records = list_domains()
    return {"success": all(item.get("success") for item in records), "ecosystem_type": "CORE", "domain_count": len(records), "entity_type_count": sum(x["entity_type_count"] for x in records), "relationship_type_count": sum(x["relationship_type_count"] for x in records), "domains": records}
