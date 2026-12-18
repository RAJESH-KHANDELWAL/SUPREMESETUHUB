"""Metadata-only provider manager for USDA NASS Quick Stats API."""
PROVIDER = {
  "slug": "usda_nass_quick_stats",
  "name": "USDA NASS Quick Stats API",
  "base": "https://quickstats.nass.usda.gov/api",
  "docs": "https://www.nass.usda.gov/Quick_Stats/",
  "auth": "USDA NASS API key required; protect key and follow current service limits.",
  "scope": "US agricultural census and survey statistics for crops, livestock, economics and geography.",
  "families": [
    "query_and_filter",
    "commodity_statistics",
    "crop_statistics",
    "livestock_statistics",
    "economic_statistics",
    "geographic_breakdowns",
    "release_and_report_data"
  ],
  "domains": [
    "agriculture_and_farming",
    "animal_and_livestock",
    "trade_and_market_access"
  ]
}
class ProviderManager:
    def metadata(self): return dict(PROVIDER)
    def status(self): return {"provider":PROVIDER["slug"],"status":"DOCUMENTED_NOT_RUNTIME_VERIFIED","live_connection_verified":False,"requests_enabled":False}
    def list_families(self): return list(PROVIDER["families"])
def get_manager(): return ProviderManager()
