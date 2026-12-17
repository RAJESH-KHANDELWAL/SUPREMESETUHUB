# GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL API ECOSYSTEM

**Ecosystem ID:** GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-API-ECOSYSTEM  
**CORE counterpart:** GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-CORE-ECOSYSTEM

## Purpose
Official programmatic data interfaces relevant to the Agriculture, Food, Natural Resources, Human and Animal CORE. This API layer owns provider discovery, API-family metadata, access qualification and future adapter boundaries. It does not own or redefine the CORE taxonomy.

## Official API providers

| Provider | Official documentation | Main coverage |
|---|---|---|
| FAOSTAT API | https://www.fao.org/faostat/en/docs/redoc-static.html | Food and agriculture statistics |
| FAO WaPOR API v3 | https://www.fao.org/in-action/remote-sensing-for-water-productivity/wapor-data-access/en | Water productivity and remote sensing |
| NASA POWER API | https://power.larc.nasa.gov/docs/services/ | Solar and meteorological data |
| World Bank Indicators API v2 | https://datahelpdesk.worldbank.org/knowledgebase/articles/889392 | Agriculture, water, land, climate and development |
| USGS Water Data APIs | https://api.waterdata.usgs.gov/docs/ | Water observations, quality and stations |
| Copernicus Data Space / Sentinel Hub | https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/ | Satellite catalogue, processing and statistics |
| WHO GHO OData API | https://www.who.int/data/gho/info/gho-odata-api | Health, nutrition and food safety indicators |
| GBIF REST API | https://techdocs.gbif.org/en/openapi/ | Biodiversity occurrences, taxonomy and datasets |
| UN Comtrade API | https://comtrade.un.org/en/api-docs | International commodity and services trade |
| OECD Data API (SDMX) | https://www.oecd.org/en/data/insights/data-explainers/2024/09/api.html | Agriculture, food, trade and policy statistics |

Fourteen official-documentation-linked providers are catalogued, including USDA NASS Quick Stats, USDA FoodData Central, NOAA NCEI Climate Data Online and Eurostat SDMX/statistics interfaces. This inventory is curated and non-exhaustive. Provider inclusion does not mean every endpoint is implemented or universally accessible.

## Provider package structure
Each provider package has __init__.py, README.md, manager.py, manager.php and service.py. WHO, GBIF, UN Comtrade and OECD packages are metadata-only scaffolds until separately tested adapters are implemented.

Packages: faostat_api_ecosystem, wapor_api_ecosystem, nasa_power_api_ecosystem, world_bank_indicators_api_ecosystem, usgs_water_data_api_ecosystem, copernicus_sentinel_hub_api_ecosystem, who_gho_api_ecosystem, gbif_api_ecosystem, un_comtrade_api_ecosystem, oecd_sdmx_api_ecosystem.

## Access qualifications
FAOSTAT uses its current production authentication instructions; WaPOR v3 is documented as no-token; NASA POWER is public with request/resolution guidance; World Bank Indicators v2 requires no key; USGS requirements vary by service; Sentinel Hub uses OAuth and may have quotas; WHO GHO provides OData; most GBIF reads are public but downloads/writes require authentication; UN Comtrade public preview is limited and bulk/async access is subscription-based; OECD access is subject to terms and rate limits.

## Operational status
The catalogue is documentation-linked, not runtime verified. It does not make network requests, store credentials, grant licences, establish data freshness or assert production readiness. API-family labels are discovery groupings, not tested endpoint adapters.
