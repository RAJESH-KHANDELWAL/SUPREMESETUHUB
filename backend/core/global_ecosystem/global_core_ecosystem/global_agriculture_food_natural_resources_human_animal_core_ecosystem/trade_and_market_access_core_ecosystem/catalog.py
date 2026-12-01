"""Structured Trade and Market Access domain catalogue."""
from copy import deepcopy
DOMAIN = {
  "domain_id": "trade_and_market_access",
  "name": "Trade and Market Access",
  "description": "Agricultural commodities, domestic and international markets, trade policy, logistics, standards and market access.",
  "subdomains": [
    {
      "subdomain_id": "commodity_markets_and_prices",
      "name": "Commodity markets and prices",
      "sequence": 1
    },
    {
      "subdomain_id": "domestic_agricultural_marketing",
      "name": "Domestic agricultural marketing",
      "sequence": 2
    },
    {
      "subdomain_id": "international_trade_and_customs",
      "name": "International trade and customs",
      "sequence": 3
    },
    {
      "subdomain_id": "trade_policy_and_market_access",
      "name": "Trade policy and market access",
      "sequence": 4
    },
    {
      "subdomain_id": "supply_chains_and_logistics",
      "name": "Supply chains and logistics",
      "sequence": 5
    },
    {
      "subdomain_id": "quality_grading_and_certification",
      "name": "Quality grading and certification",
      "sequence": 6
    },
    {
      "subdomain_id": "tariffs_sps_and_trade_facilitation",
      "name": "Tariffs, SPS and trade facilitation",
      "sequence": 7
    }
  ],
  "authoritative_source_names": [
    "WTO",
    "UN Comtrade",
    "UNCTAD",
    "ITC",
    "OECD",
    "World Bank"
  ],
  "layer": "GLOBAL_CORE",
  "status": "REGISTERED_METADATA",
  "api_ownership": "API ecosystem owns endpoint definitions, authentication and network adapters"
}
def get_catalog(): return deepcopy(DOMAIN)
def list_subdomains(): return deepcopy(DOMAIN["subdomains"])
