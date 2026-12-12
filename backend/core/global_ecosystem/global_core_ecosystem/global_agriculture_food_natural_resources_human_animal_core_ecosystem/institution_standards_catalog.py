"""Curated institution and standards crosswalk for Agriculture/Food CORE.

Mappings show relevance to repository-owned stable domain IDs, not legal ownership
or universal regulatory jurisdiction.
"""
from copy import deepcopy

INSTITUTIONS = (
 {"slug":"fao","name":"Food and Agriculture Organization of the United Nations","url":"https://www.fao.org/","domains":["agriculture_and_farming","food_systems","natural_resources","water_and_irrigation","animal_and_livestock","fisheries_and_aquaculture","trade_and_market_access","governance_and_standards"],"role":"UN specialized agency for food, agriculture, forestry and fisheries"},
 {"slug":"who","name":"World Health Organization","url":"https://www.who.int/","domains":["food_systems","animal_and_livestock","human_and_communities","governance_and_standards"],"role":"Public health, nutrition, food safety and One Health"},
 {"slug":"wfp","name":"World Food Programme","url":"https://www.wfp.org/","domains":["food_systems","human_and_communities","climate_and_environment"],"role":"Food assistance, hunger analysis and emergency response"},
 {"slug":"ifad","name":"International Fund for Agricultural Development","url":"https://www.ifad.org/","domains":["agriculture_and_farming","human_and_communities"],"role":"Rural development and smallholder livelihoods"},
 {"slug":"ilo","name":"International Labour Organization","url":"https://www.ilo.org/","domains":["human_and_communities","agriculture_and_farming","governance_and_standards"],"role":"Decent work and rural employment"},
 {"slug":"woah","name":"World Organisation for Animal Health","url":"https://www.woah.org/","domains":["animal_and_livestock","fisheries_and_aquaculture","governance_and_standards"],"role":"Animal health and welfare standards"},
 {"slug":"ippc","name":"International Plant Protection Convention","url":"https://www.ippc.int/","domains":["agriculture_and_farming","natural_resources","governance_and_standards"],"role":"International plant-health standards"},
 {"slug":"codex","name":"Codex Alimentarius Commission","url":"https://www.fao.org/fao-who-codexalimentarius/","domains":["food_systems","trade_and_market_access","governance_and_standards"],"role":"FAO/WHO international food standards"},
 {"slug":"unep","name":"United Nations Environment Programme","url":"https://www.unep.org/","domains":["natural_resources","climate_and_environment","water_and_irrigation"],"role":"Environmental assessment and policy"},
 {"slug":"wmo","name":"World Meteorological Organization","url":"https://wmo.int/","domains":["climate_and_environment","agriculture_and_farming","water_and_irrigation"],"role":"Weather, climate and hydrological coordination"},
 {"slug":"unfccc","name":"United Nations Framework Convention on Climate Change","url":"https://unfccc.int/","domains":["climate_and_environment","agriculture_and_farming","natural_resources"],"role":"International climate treaty process"},
 {"slug":"un_water","name":"UN-Water","url":"https://www.unwater.org/","domains":["water_and_irrigation","natural_resources","human_and_communities"],"role":"UN system freshwater coordination"},
 {"slug":"cgiar","name":"CGIAR","url":"https://www.cgiar.org/","domains":["agriculture_and_farming","food_systems","animal_and_livestock","fisheries_and_aquaculture","climate_and_environment","research_and_knowledge"],"role":"Global agricultural research partnership"},
 {"slug":"world_bank","name":"World Bank","url":"https://www.worldbank.org/","domains":["agriculture_and_farming","food_systems","water_and_irrigation","human_and_communities","trade_and_market_access"],"role":"Development finance and country indicators"},
 {"slug":"wto","name":"World Trade Organization","url":"https://www.wto.org/","domains":["trade_and_market_access","governance_and_standards","food_systems"],"role":"Multilateral trade rules including SPS and TBT"},
 {"slug":"unctad","name":"United Nations Trade and Development","url":"https://unctad.org/","domains":["trade_and_market_access","human_and_communities"],"role":"Trade, investment and development analysis"},
 {"slug":"oecd","name":"Organisation for Economic Co-operation and Development","url":"https://www.oecd.org/","domains":["agriculture_and_farming","food_systems","trade_and_market_access","governance_and_standards"],"role":"Agricultural policy and economic statistics"},
 {"slug":"gbif","name":"Global Biodiversity Information Facility","url":"https://www.gbif.org/","domains":["natural_resources","climate_and_environment","research_and_knowledge"],"role":"Intergovernmental biodiversity data infrastructure"},
 {"slug":"noaa","name":"National Oceanic and Atmospheric Administration","url":"https://www.noaa.gov/","domains":["climate_and_environment","water_and_irrigation","fisheries_and_aquaculture"],"role":"Ocean, atmosphere, fisheries and climate science"},
 {"slug":"nasa","name":"National Aeronautics and Space Administration","url":"https://www.nasa.gov/","domains":["agriculture_and_farming","water_and_irrigation","climate_and_environment","technology_and_innovation"],"role":"Earth observation and geospatial science"},
 {"slug":"copernicus","name":"Copernicus Programme","url":"https://www.copernicus.eu/","domains":["agriculture_and_farming","natural_resources","water_and_irrigation","climate_and_environment"],"role":"European Union Earth-observation programme"},
 {"slug":"irri","name":"International Rice Research Institute","url":"https://www.irri.org/","domains":["agriculture_and_farming","food_systems","research_and_knowledge"],"role":"International rice research"},
 {"slug":"cimmyt","name":"International Maize and Wheat Improvement Center","url":"https://www.cimmyt.org/","domains":["agriculture_and_farming","food_systems","research_and_knowledge"],"role":"Maize and wheat research"},
 {"slug":"unicef","name":"United Nations Children's Fund","url":"https://www.unicef.org/","domains":["human_and_communities","food_systems"],"role":"Child nutrition, water and community outcomes"},
 {"slug":"itc","name":"International Trade Centre","url":"https://www.intracen.org/","domains":["trade_and_market_access","human_and_communities"],"role":"Trade development and market access"},
)

STANDARDS = (
 {"slug":"codex_standards","name":"Codex Alimentarius standards","authority":"Codex Alimentarius Commission","url":"https://www.fao.org/fao-who-codexalimentarius/codex-texts/en/","domains":["food_systems","trade_and_market_access","governance_and_standards"]},
 {"slug":"ippc_ispm","name":"International Standards for Phytosanitary Measures (ISPMs)","authority":"IPPC","url":"https://www.ippc.int/en/core-activities/standards-setting/ispms/","domains":["agriculture_and_farming","natural_resources","governance_and_standards"]},
 {"slug":"woah_standards","name":"WOAH international standards","authority":"WOAH","url":"https://www.woah.org/en/what-we-do/standards/","domains":["animal_and_livestock","governance_and_standards"]},
 {"slug":"wto_sps","name":"WTO Agreement on Sanitary and Phytosanitary Measures","authority":"WTO","url":"https://www.wto.org/english/tratop_e/sps_e/spsagr_e.htm","domains":["food_systems","animal_and_livestock","agriculture_and_farming","trade_and_market_access","governance_and_standards"]},
 {"slug":"wto_tbt","name":"WTO Agreement on Technical Barriers to Trade","authority":"WTO","url":"https://www.wto.org/english/tratop_e/tbt_e/tbt_e.htm","domains":["trade_and_market_access","governance_and_standards"]},
 {"slug":"cbd_gbf","name":"Kunming-Montreal Global Biodiversity Framework","authority":"Convention on Biological Diversity","url":"https://www.cbd.int/gbf","domains":["natural_resources","climate_and_environment","governance_and_standards"]},
 {"slug":"unfccc_paris","name":"Paris Agreement","authority":"UNFCCC","url":"https://unfccc.int/process-and-meetings/the-paris-agreement","domains":["climate_and_environment","agriculture_and_farming","natural_resources"]},
)

def list_institutions(domain_id=None):
    items = INSTITUTIONS if domain_id is None else tuple(x for x in INSTITUTIONS if domain_id in x["domains"])
    return deepcopy(list(items))

def list_standards(domain_id=None):
    items = STANDARDS if domain_id is None else tuple(x for x in STANDARDS if domain_id in x["domains"])
    return deepcopy(list(items))

def get_institution(slug):
    key = str(slug).strip().casefold().replace("-", "_")
    return next((deepcopy(x) for x in INSTITUTIONS if x["slug"] == key), None)

def get_register_summary():
    return {"institution_count":len(INSTITUTIONS),"standards_framework_count":len(STANDARDS),
            "live_data_verified":False,"provider_connections_verified":False,
            "note":"Curated domain relevance crosswalk; not a universal jurisdiction or endorsement claim."}
