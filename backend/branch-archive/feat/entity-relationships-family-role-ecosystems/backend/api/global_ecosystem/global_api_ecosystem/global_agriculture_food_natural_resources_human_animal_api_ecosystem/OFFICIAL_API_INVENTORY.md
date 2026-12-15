# Agriculture / Food / Natural Resources / Human / Animal — Official API Inventory

**Snapshot:** 2026-12-01  
**Type:** Official-documentation-linked discovery register  
**Completeness:** Curated and non-exhaustive; provider documentation is the source of truth.

| Provider | Official documentation | Coverage | Access qualification |
|---|---|---|---|
| USDA NASS Quick Stats API | https://www.nass.usda.gov/Quick_Stats/ | US agricultural census and survey statistics for crops, livestock, economics and geography. | USDA NASS API key required; protect key and follow current service limits. |
| USDA FoodData Central API | https://fdc.nal.usda.gov/api-guide/ | Food composition, nutrient values, branded foods, foundation foods and food search/details. | data.gov API key required; published rate limits apply. |
| NOAA NCEI Climate Data Online API | https://www.ncei.noaa.gov/support/access-data-service-api-user-documentation | Climate datasets, stations, locations, daily/monthly observations and meteorological records. | NCEI token required for CDO API; token-specific request limits apply. |
| Eurostat Data and SDMX APIs | https://ec.europa.eu/eurostat/en/web/user-guides/data-browser/api-data-access/api-introduction | European agriculture, food, forestry, fisheries, environment, trade and rural development statistics where published. | Public REST/SDMX access; dataset and format constraints apply. |
| FAOSTAT | https://www.fao.org/faostat/en/docs/redoc-static.html | Global food and agriculture statistics | Current production authentication per FAO docs |
| FAO WaPOR v3 | https://www.fao.org/in-action/remote-sensing-for-water-productivity/wapor-data-access/en | Agricultural water and land productivity | FAO documents v3 without token |
| NASA POWER | https://power.larc.nasa.gov/docs/services/ | Solar and meteorological data | Public API; request/resolution guidance applies |
| World Bank Indicators API v2 | https://datahelpdesk.worldbank.org/knowledgebase/articles/889392 | Agriculture, water, land, climate and development indicators | No key required for Indicators v2 |
| USGS Water Data APIs | https://api.waterdata.usgs.gov/docs/ | Water observations, quality, stations and geospatial services | Requirements vary by service; use modern APIs |
| Copernicus Data Space / Sentinel Hub | https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/ | Satellite catalogue, imagery processing and statistics | OAuth/account and quota conditions apply |
| WHO GHO OData | https://www.who.int/data/gho/info/gho-odata-api | Health and nutrition indicators | Public OData interface; verify current conditions |
| GBIF REST API | https://techdocs.gbif.org/en/openapi/ | Biodiversity occurrences, taxonomy and datasets | Public reads; some operations require authentication |
| UN Comtrade API | https://comtrade.un.org/en/api-docs | International commodity and services trade | Preview and subscription access differ |
| OECD Data API (SDMX) | https://www.oecd.org/en/data/insights/data-explainers/2024/09/api.html | Agriculture, food, trade and policy statistics | Service-specific terms and limits |

## API-family classification

Provider API-family entries in catalog.py are discovery categories based on linked provider documentation. They are not endpoint-level adapters unless separately implemented and tested.

## Lifecycle and migration controls

- Use modern USGS Water Data APIs at api.waterdata.usgs.gov; legacy Water Services are scheduled for decommissioning in 2027.
- NOAA NCEI CDO and USDA FoodData Central/NASS credentials must never be committed to source control.
- Eurostat provides Statistics, SDMX 3.0, SDMX 2.1 and Catalogue API families.
- FAO WaPOR v3 must not inherit obsolete v2 token instructions.

## Status semantics

DOCUMENTED_NOT_RUNTIME_VERIFIED means documentation is registered but no live request is claimed. API existence, credentials, account enablement, authorization and connectivity are separate states. These managers do not make network requests or store secrets.
