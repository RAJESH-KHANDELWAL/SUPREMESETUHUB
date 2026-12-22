"""FAO-aligned official topic inventory for the global agriculture CORE.

FAO publishes thematic areas and sector resources rather than one exhaustive,
normative global taxonomy. Entries below are source-linked classifications.
"""
from copy import deepcopy

FAO_SOURCE = "https://www.fao.org/themes/en/"
FAO_BIODIVERSITY_SOURCE = "https://www.fao.org/biodiversity/topics/en"
FAO_SECTORS_SOURCE = "https://www.fao.org/bioeconomy/thematic-areas/agricultural-subsectors/en"

OFFICIAL_TOPICS = [
    {"slug":"agrifood_systems","name":"Agrifood Systems","group":"FOOD_SYSTEMS","source_url":FAO_SOURCE},
    {"slug":"crop_production","name":"Plant Production and Protection","group":"CROPS_AND_HORTICULTURE","source_url":FAO_SOURCE},
    {"slug":"seeds_and_genetic_resources","name":"Seeds and Genetic Resources","group":"CROPS_AND_HORTICULTURE","source_url":FAO_SOURCE},
    {"slug":"horticulture","name":"Horticulture","group":"CROPS_AND_HORTICULTURE","source_url":FAO_SOURCE},
    {"slug":"agroecology","name":"Agroecology","group":"SUSTAINABLE_PRODUCTION","source_url":FAO_SOURCE},
    {"slug":"conservation_agriculture","name":"Conservation Agriculture","group":"SUSTAINABLE_PRODUCTION","source_url":FAO_SOURCE},
    {"slug":"plant_health_and_pests","name":"Pest and Pesticide Management","group":"PLANT_HEALTH","source_url":FAO_SOURCE},
    {"slug":"animal_production","name":"Animal Production","group":"LIVESTOCK_AND_ANIMAL_HEALTH","source_url":FAO_SOURCE},
    {"slug":"animal_health","name":"Animal Health and One Health","group":"LIVESTOCK_AND_ANIMAL_HEALTH","source_url":FAO_SOURCE},
    {"slug":"livestock_systems","name":"Livestock Systems","group":"LIVESTOCK_AND_ANIMAL_HEALTH","source_url":FAO_SOURCE},
    {"slug":"dairy_and_poultry","name":"Dairy and Poultry Production","group":"LIVESTOCK_AND_ANIMAL_HEALTH","source_url":FAO_SOURCE},
    {"slug":"fisheries","name":"Fisheries","group":"FISHERIES_AND_AQUACULTURE","source_url":FAO_SECTORS_SOURCE},
    {"slug":"aquaculture","name":"Aquaculture","group":"FISHERIES_AND_AQUACULTURE","source_url":FAO_SECTORS_SOURCE},
    {"slug":"forestry","name":"Forests and Forestry","group":"FORESTS_AND_BIODIVERSITY","source_url":FAO_SECTORS_SOURCE},
    {"slug":"biodiversity","name":"Biodiversity","group":"FORESTS_AND_BIODIVERSITY","source_url":FAO_BIODIVERSITY_SOURCE},
    {"slug":"wildlife","name":"Wildlife","group":"FORESTS_AND_BIODIVERSITY","source_url":FAO_BIODIVERSITY_SOURCE},
    {"slug":"land_and_soils","name":"Land and Soil Resources","group":"LAND_WATER_AND_RESOURCES","source_url":FAO_SOURCE},
    {"slug":"water_and_irrigation","name":"Land and Water","group":"LAND_WATER_AND_RESOURCES","source_url":FAO_SOURCE},
    {"slug":"climate_change","name":"Climate Change and Climate Action","group":"CLIMATE_AND_RESILIENCE","source_url":FAO_SOURCE},
    {"slug":"resilience_and_emergencies","name":"Resilience and Emergencies","group":"CLIMATE_AND_RESILIENCE","source_url":FAO_SOURCE},
    {"slug":"food_safety","name":"Food Safety and Feed Safety","group":"FOOD_QUALITY_AND_NUTRITION","source_url":FAO_SOURCE},
    {"slug":"nutrition","name":"Nutrition and Food Security","group":"FOOD_QUALITY_AND_NUTRITION","source_url":FAO_SOURCE},
    {"slug":"food_loss_and_waste","name":"Food Loss and Food Waste","group":"FOOD_QUALITY_AND_NUTRITION","source_url":FAO_SOURCE},
    {"slug":"digital_agriculture","name":"Digital Agriculture","group":"SCIENCE_TECHNOLOGY_AND_INNOVATION","source_url":FAO_SOURCE},
    {"slug":"biotechnology","name":"Biotechnology","group":"SCIENCE_TECHNOLOGY_AND_INNOVATION","source_url":FAO_SOURCE},
    {"slug":"research_and_extension","name":"Research and Extension","group":"SCIENCE_TECHNOLOGY_AND_INNOVATION","source_url":FAO_SOURCE},
    {"slug":"mechanization","name":"Agricultural Mechanization","group":"SCIENCE_TECHNOLOGY_AND_INNOVATION","source_url":FAO_SOURCE},
    {"slug":"agrifood_economics","name":"Agrifood Economics and Investment","group":"TRADE_MARKETS_AND_ECONOMICS","source_url":FAO_SOURCE},
    {"slug":"trade_and_market_access","name":"Trade and Market Access","group":"TRADE_MARKETS_AND_ECONOMICS","source_url":FAO_SOURCE},
    {"slug":"rural_livelihoods","name":"Rural Livelihoods and Employment","group":"PEOPLE_AND_GOVERNANCE","source_url":FAO_SOURCE},
    {"slug":"governance_and_policy","name":"Policy Support and Governance","group":"PEOPLE_AND_GOVERNANCE","source_url":FAO_SOURCE},
    {"slug":"indigenous_peoples_and_inclusion","name":"Indigenous Peoples and Inclusion","group":"PEOPLE_AND_GOVERNANCE","source_url":FAO_SOURCE},
]

def list_official_topics(group=None):
    items = OFFICIAL_TOPICS if group is None else [
        item for item in OFFICIAL_TOPICS if item["group"] == str(group).strip().upper()
    ]
    return deepcopy(items)

def get_official_topic(slug):
    key = str(slug).strip().casefold().replace("-", "_")
    return next((deepcopy(item) for item in OFFICIAL_TOPICS if item["slug"] == key), None)

def official_topic_summary():
    groups = sorted({item["group"] for item in OFFICIAL_TOPICS})
    return {
        "provider": "FAO",
        "source_type": "official_thematic_and_sector_catalogue",
        "topic_count": len(OFFICIAL_TOPICS),
        "group_count": len(groups),
        "groups": groups,
        "topics": [item["slug"] for item in OFFICIAL_TOPICS],
        "is_exhaustive_global_taxonomy": False,
        "runtime_verified": False,
        "note": "FAO publishes themes and sector resources, not one exhaustive normative domain taxonomy.",
    }
