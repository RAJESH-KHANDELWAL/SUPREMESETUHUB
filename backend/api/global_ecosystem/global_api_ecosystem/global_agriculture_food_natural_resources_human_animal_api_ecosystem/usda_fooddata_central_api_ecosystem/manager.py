"""Metadata-only provider manager for USDA FoodData Central API."""
PROVIDER = {
  "slug": "usda_fooddata_central",
  "name": "USDA FoodData Central API",
  "base": "https://api.nal.usda.gov/fdc/v1",
  "docs": "https://fdc.nal.usda.gov/api-guide/",
  "auth": "data.gov API key required; published rate limits apply.",
  "scope": "Food composition, nutrient values, branded foods, foundation foods and food search/details.",
  "families": [
    "food_search",
    "food_details",
    "food_categories",
    "food_data_types",
    "nutrient_metadata"
  ],
  "domains": [
    "food_systems",
    "human_and_communities"
  ]
}
class ProviderManager:
    def metadata(self): return dict(PROVIDER)
    def status(self): return {"provider":PROVIDER["slug"],"status":"DOCUMENTED_NOT_RUNTIME_VERIFIED","live_connection_verified":False,"requests_enabled":False}
    def list_families(self): return list(PROVIDER["families"])
def get_manager(): return ProviderManager()
