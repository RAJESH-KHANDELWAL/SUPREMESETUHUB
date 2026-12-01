# GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL API ECOSYSTEM

**Ecosystem ID:** `GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-API-ECOSYSTEM`

**Canonical subject name:** `GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL`

**CORE counterpart:** `GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL CORE ECOSYSTEM`

## Purpose and boundary
A source-linked inventory of official public-sector and intergovernmental APIs relevant to the same Agriculture, Food, Natural Resources, Human and Animal subject scope defined by the canonical CORE ecosystem.

This is a discovery/metadata layer. It makes no live provider requests, stores no credentials, and does not claim licensing, account entitlement, operational readiness or runtime connectivity. The adjacent CORE ecosystem remains the canonical taxonomy owner; this API layer must not fork its domain identifiers.

## Official provider inventory

| Provider/API | Official documentation | Coverage |
|---|---|---|
| FAOSTAT API | https://www.fao.org/faostat/en/docs/redoc-static.html | Food and agriculture statistics, dimensions, data, metadata and reports |
| FAO WaPOR API v3 | https://www.fao.org/in-action/remote-sensing-for-water-productivity/wapor-data-access/en | Water productivity, raster data, area statistics and time series |
| NASA POWER API | https://power.larc.nasa.gov/docs/services/ | Solar and meteorological data, including Agriculture community formats |
| World Bank Indicators API v2 | https://datahelpdesk.worldbank.org/knowledgebase/articles/889392 | Agriculture, rural development, water, land, climate and development indicators |
| USGS Water Data APIs | https://api.waterdata.usgs.gov/docs/ | Water observations, locations, water quality, statistics and imagery |
| Copernicus Data Space / Sentinel Hub APIs | https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/ | Satellite catalogue, imagery processing and statistical analysis |

This is a curated, non-exhaustive inventory; there is no single universal global agriculture API list.

## Provider packages
Each provider package contains `__init__.py`, `README.md`, `manager.py`, `manager.php` and `service.py`:
- `faostat_api_ecosystem/`
- `wapor_api_ecosystem/`
- `nasa_power_api_ecosystem/`
- `world_bank_indicators_api_ecosystem/`
- `usgs_water_data_api_ecosystem/`
- `copernicus_sentinel_hub_api_ecosystem/`

## Access qualifications
- FAOSTAT production endpoints use bearer authentication; follow the current official login/token documentation.
- FAO states WaPOR v3 does not require a token; older v2 token instructions are outdated.
- NASA POWER publishes spatial-resolution and request-volume guidance.
- World Bank Indicators API v2 does not require API keys; v1 is superseded.
- USGS requirements vary by service; API keys can raise rate limits for some APIs. Legacy Water Services remain separately labelled.
- Sentinel Hub uses OAuth and some APIs require eligible accounts or quotas.

## Canonical source references
- FAOSTAT: https://www.fao.org/faostat/en/docs/redoc-static.html
- FAOSTAT API portal announcement: https://www.fao.org/statistics/highlights-archive/highlights-detail/faostat-launches-a-new-api-developer-portal-to-make-data-access-easier/en
- WaPOR: https://www.fao.org/in-action/remote-sensing-for-water-productivity/wapor-data-access/en
- NASA POWER services: https://power.larc.nasa.gov/docs/services/
- NASA POWER Daily API: https://power.larc.nasa.gov/docs/services/api/temporal/daily/
- World Bank Indicators API v2: https://datahelpdesk.worldbank.org/knowledgebase/articles/889392
- USGS Water Data APIs: https://api.waterdata.usgs.gov/docs/
- Copernicus Sentinel Hub APIs: https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/

**Inventory status:** official-documentation-linked; not runtime-verified.
