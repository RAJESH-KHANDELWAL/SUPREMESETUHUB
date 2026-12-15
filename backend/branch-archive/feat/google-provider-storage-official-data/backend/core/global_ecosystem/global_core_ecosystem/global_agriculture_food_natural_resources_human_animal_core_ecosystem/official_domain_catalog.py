"""Source-backed Agriculture/Food CORE inventory.

FAO thematic areas and FAOSTAT data domains are represented as separate
source classifications; they are not asserted to be a single FAO taxonomy.
"""
from __future__ import annotations

FAO_THEMES_SOURCE = "https://www.fao.org/themes/en"
FAOSTAT_SOURCE = "https://www.fao.org/faostat/en/"
FAOSTAT_DOMAIN_REFERENCE = "https://www.fao.org/family-farming/data-sources/en/"

FAOSTAT_DOMAINS = (
    "Production", "Trade", "SUA/FBS", "Food Security", "Prices",
    "Investment", "Inputs", "Population", "Emissions",
    "Agri-environmental Indicators", "Forestry", "ASTI R&D Indicators",
    "Emergency Response",
)

FAO_THEMATIC_AREAS = (
    "Agrifood Economics", "Agrifood Systems", "Agroecology",
    "Animal Genetics", "Animal Health", "Animal Production",
    "Antimicrobial Resistance", "Aquaculture", "Biodiversity",
    "Biotechnology", "Capacity Development", "Child Labour in Agriculture",
    "Climate Change", "Communication for Development", "Conservation Agriculture",
    "Dairy Production and Products", "Decent Rural Employment", "Desert Locust",
    "Development Law", "Digital Agriculture", "Domestic Animal Diversity",
    "Early Warning", "Emergencies and Resilience", "Energy",
    "Environmental and Social Safeguards", "Fall Armyworm", "Family Farming",
    "Farmer Field Schools", "Feed Safety", "Fisheries", "Food Labelling",
    "Food Loss and Food Waste", "Food Safety", "Forests", "Gender",
    "Genetic Resources", "Globally Important Agricultural Heritage Systems",
    "Governance of Tenure", "Green Cities Initiative", "Hunger and Food Insecurity",
    "Inclusivity in Agrifood Systems", "Indigenous Peoples", "Inland Fisheries",
    "Innovation at FAO", "Joint Work on Agriculture", "Land and Water",
    "Livestock and the Environment", "Livestock Systems", "Mechanization",
    "Migration", "Nutrition", "One Country One Priority Product",
    "One Health", "Pastoralist Knowledge Hub", "Pest and Pesticide Management",
    "Peste des petits ruminants", "Plant Production and Protection",
    "Policy Support and Governance Gateway", "Pollination",
    "Poultry Production and Products", "Prices", "Research and Extension",
    "Resilience", "Right to Food", "Rural Youth", "School Food",
    "Science, Technology and Innovation", "Seeds",
    "Small Island Developing States, Least Developed Countries and Landlocked Developing Countries",
    "Soils", "Social Protection", "Support to Investment",
    "Sustainable Development Goals", "Trade",
    "Transboundary Plant Pests and Diseases", "World Food Situation",
)

def list_fao_thematic_areas() -> list[str]:
    return list(FAO_THEMATIC_AREAS)

def list_faostat_domains() -> list[str]:
    return list(FAOSTAT_DOMAINS)

def get_official_inventory() -> dict[str, object]:
    return {
        "source_authority": "Food and Agriculture Organization of the United Nations (FAO)",
        "classification_note": "FAO thematic areas and FAOSTAT data domains are distinct official source classifications, not one unified taxonomy.",
        "sources": {
            "fao_thematic_areas": FAO_THEMES_SOURCE,
            "faostat": FAOSTAT_SOURCE,
            "faostat_domain_reference": FAOSTAT_DOMAIN_REFERENCE,
        },
        "fao_thematic_area_count": len(FAO_THEMATIC_AREAS),
        "fao_thematic_areas": list_fao_thematic_areas(),
        "faostat_domain_count": len(FAOSTAT_DOMAINS),
        "faostat_domains": list_faostat_domains(),
        "live_data_verified": False,
        "provider_connections_verified": False,
    }
