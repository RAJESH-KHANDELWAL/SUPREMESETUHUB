"""Metadata-only provider manager for Eurostat Data and SDMX APIs."""
PROVIDER = {
  "slug": "eurostat_sdmx",
  "name": "Eurostat Data and SDMX APIs",
  "base": "https://ec.europa.eu/eurostat/api",
  "docs": "https://ec.europa.eu/eurostat/en/web/user-guides/data-browser/api-data-access/api-introduction",
  "auth": "Public REST/SDMX access; dataset and format constraints apply.",
  "scope": "European agriculture, food, forestry, fisheries, environment, trade and rural development statistics where published.",
  "families": [
    "statistics_api",
    "sdmx_30_data_and_metadata",
    "sdmx_21_data_and_metadata",
    "catalogue_and_dataset_discovery",
    "table_of_contents_and_dcat"
  ],
  "domains": [
    "agriculture_and_farming",
    "food_systems",
    "natural_resources",
    "fisheries_and_aquaculture",
    "trade_and_market_access",
    "climate_and_environment"
  ]
}
class ProviderManager:
    def metadata(self): return dict(PROVIDER)
    def status(self): return {"provider":PROVIDER["slug"],"status":"DOCUMENTED_NOT_RUNTIME_VERIFIED","live_connection_verified":False,"requests_enabled":False}
    def list_families(self): return list(PROVIDER["families"])
def get_manager(): return ProviderManager()
