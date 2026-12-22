"""Metadata-only provider manager for NOAA NCEI Climate Data Online API."""
PROVIDER = {
  "slug": "noaa_ncei_climate",
  "name": "NOAA NCEI Climate Data Online API",
  "base": "https://www.ncei.noaa.gov/cdo-web/api/v2",
  "docs": "https://www.ncei.noaa.gov/support/access-data-service-api-user-documentation",
  "auth": "NCEI token required for CDO API; token-specific request limits apply.",
  "scope": "Climate datasets, stations, locations, daily/monthly observations and meteorological records.",
  "families": [
    "datasets",
    "data_categories",
    "data_types",
    "stations_and_locations",
    "observations",
    "metadata_and_discovery"
  ],
  "domains": [
    "climate_and_environment",
    "agriculture_and_farming",
    "water_and_irrigation"
  ]
}
class ProviderManager:
    def metadata(self): return dict(PROVIDER)
    def status(self): return {"provider":PROVIDER["slug"],"status":"DOCUMENTED_NOT_RUNTIME_VERIFIED","live_connection_verified":False,"requests_enabled":False}
    def list_families(self): return list(PROVIDER["families"])
def get_manager(): return ProviderManager()
