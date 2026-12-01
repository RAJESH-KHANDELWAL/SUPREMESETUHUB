"""Official-source-linked agriculture and natural resources API inventory; metadata only."""
from copy import deepcopy
API_PROVIDERS = [
    {
        "slug": "faostat",
        "name": "FAOSTAT API",
        "base": "https://faostatservices.fao.org/api/v1",
        "docs": "https://www.fao.org/faostat/en/docs/redoc-static.html",
        "auth": "Bearer authentication; follow the current production login/token flow in the reference.",
        "scope": "Food and agriculture statistics, crops, livestock, fisheries, forestry, trade, land, inputs and food security.",
        "families": [
            "data",
            "codes_and_dimensions",
            "domains_and_groups",
            "metadata_and_definitions",
            "bulk_downloads_and_documents",
            "rankings_and_reports",
            "search_and_suggestions",
            "history_updates",
            "authentication_and_health"
        ],
        "note": "Use the production host and current developer reference; endpoint and domain availability can change."
    },
    {
        "slug": "wapor",
        "name": "FAO WaPOR API v3",
        "base": "FAO WaPOR API v3",
        "docs": "https://www.fao.org/in-action/remote-sensing-for-water-productivity/wapor-data-access/en",
        "auth": "FAO states WaPOR v3 requires no API key/token; older v2 token instructions are outdated.",
        "scope": "Remote-sensing water productivity, land and water productivity indicators, time series, area statistics and data retrieval.",
        "families": [
            "catalogue_and_metadata",
            "map_and_raster_data",
            "area_statistics",
            "time_series",
            "data_download"
        ],
        "note": "Do not apply WaPOR v2 token instructions to v3."
    },
    {
        "slug": "nasa_power",
        "name": "NASA POWER API",
        "base": "https://power.larc.nasa.gov/api",
        "docs": "https://power.larc.nasa.gov/docs/services/",
        "auth": "Public data API; observe published request and spatial-resolution guidance.",
        "scope": "Global solar and meteorological analysis-ready data for agriculture, energy and infrastructure.",
        "families": [
            "daily_point_and_regional",
            "hourly_point_and_regional",
            "monthly_and_climatology",
            "parameter_dictionary_and_metadata",
            "availability_and_release_information"
        ],
        "note": "Avoid repeated requests for the same grid cell or resolutions finer than the source data."
    },
    {
        "slug": "world_bank_indicators",
        "name": "World Bank Indicators API v2",
        "base": "https://api.worldbank.org/v2",
        "docs": "https://datahelpdesk.worldbank.org/knowledgebase/articles/889392",
        "auth": "No API key or authentication required for Indicators API v2.",
        "scope": "Agriculture, rural development, food systems, water, land, climate and development indicators.",
        "families": [
            "country_and_region_metadata",
            "indicator_catalogue",
            "indicator_time_series",
            "sources_and_topics",
            "income_and_lending_groups"
        ],
        "note": "Use v2; the official documentation states v1 is superseded."
    },
    {
        "slug": "usgs_water_data",
        "name": "USGS Water Data APIs",
        "base": "https://api.waterdata.usgs.gov",
        "docs": "https://api.waterdata.usgs.gov/docs/",
        "auth": "Requirements vary by service; an API key can provide higher rate limits for some services.",
        "scope": "Water observations, locations, water quality, statistics and imagery for irrigation, watersheds and hydrology.",
        "families": [
            "ogc_water_data",
            "stac_catalogue",
            "water_quality_samples",
            "water_quality_portal",
            "station_imagery_nims",
            "water_data_statistics",
            "legacy_water_services"
        ],
        "note": "Keep current API families distinct from legacy Water Services."
    },
    {
        "slug": "copernicus_sentinel_hub",
        "name": "Copernicus Data Space / Sentinel Hub APIs",
        "base": "https://sh.dataspace.copernicus.eu",
        "docs": "https://documentation.dataspace.copernicus.eu/APIs/SentinelHub/",
        "auth": "OAuth client credentials; account, quota or service eligibility requirements may apply.",
        "scope": "Satellite imagery discovery, processing and statistics for crop monitoring, land cover, vegetation and parcel analysis.",
        "families": [
            "catalog_api",
            "process_api",
            "statistical_api",
            "batch_processing_api",
            "batch_statistical_api",
            "ogc_services",
            "byoc_api"
        ],
        "note": "Do not imply universal access or entitlement; some services have account and quota restrictions."
    }
]
def list_api_providers():
    return deepcopy(API_PROVIDERS)
def get_api_provider(slug):
    key = str(slug).strip().casefold().replace("-", "_")
    return next((deepcopy(x) for x in API_PROVIDERS if x["slug"] == key), None)
def list_api_families():
    return [{"provider_slug": p["slug"], "provider_name": p["name"], "family_slug": f, "docs_url": p["docs"]}
            for p in API_PROVIDERS for f in p["families"]]
def get_api_family(provider_slug, family_slug):
    p = get_api_provider(provider_slug)
    key = str(family_slug).strip().casefold().replace("-", "_")
    if not p or key not in p["families"]:
        return None
    return {"provider_slug": p["slug"], "provider_name": p["name"], "family_slug": key,
            "docs_url": p["docs"], "base_url": p["base"], "status": "DOCUMENTED_NOT_RUNTIME_VERIFIED"}
