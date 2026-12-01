# Agriculture, Food and Natural Resources — Official Domain Inventory

**Canonical CORE:** GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL CORE ECOSYSTEM  
**Reviewed:** 2026-12-01  
**Purpose:** map each CORE domain to authoritative global organizations, data programmes or standards.

This is a curated source map for taxonomy and discovery. It does not imply endorsement, legal authority over every jurisdiction, API integration, data licensing or live connectivity.

| CORE domain | Stable domain ID | Authoritative organizations / official sources | Scope represented |
|---|---|---|
| Agriculture and Farming | `agriculture_and_farming` | FAO — https://www.fao.org/ ; CGIAR — https://www.cgiar.org/ | Crops, farming systems, agricultural production, research and extension |
| Food Systems | `food_systems` | FAO — https://www.fao.org/ ; WHO Food Safety — https://www.who.int/health-topics/food-safety | Food production, food security, nutrition and food safety |
| Natural Resources | `natural_resources` | UNEP — https://www.unep.org/ ; FAO Forestry — https://www.fao.org/forestry/ | Land, soil, forests, biodiversity and resource stewardship |
| Water and Irrigation | `water_and_irrigation` | UN-Water — https://www.unwater.org/ ; FAO AQUASTAT — https://www.fao.org/aquastat/ | Water resources, irrigation, water use and watershed context |
| Human and Communities | `human_and_communities` | IFAD — https://www.ifad.org/ ; ILO — https://www.ilo.org/ | Rural livelihoods, communities, decent work and inclusive development |
| Animal and Livestock | `animal_and_livestock` | WOAH — https://www.woah.org/ ; FAO Animal Production and Health — https://www.fao.org/animal-production-health/ | Animal health, welfare, livestock production and veterinary standards |
| Fisheries and Aquaculture | `fisheries_and_aquaculture` | FAO Fisheries and Aquaculture — https://www.fao.org/fishery/ ; IMO — https://www.imo.org/ | Fisheries, aquaculture and aquatic resource management |
| Climate and Environment | `climate_and_environment` | WMO — https://wmo.int/ ; UNFCCC — https://unfccc.int/ ; UNEP — https://www.unep.org/ | Climate observations, adaptation, emissions and environmental safeguards |
| Research and Knowledge | `research_and_knowledge` | CGIAR — https://www.cgiar.org/ ; FAO — https://www.fao.org/ | Agricultural research, innovation, evidence and knowledge exchange |
| Technology and Innovation | `technology_and_innovation` | FAO — https://www.fao.org/ ; WIPO — https://www.wipo.int/ | Agri-tech, innovation, intellectual property and technology transfer |
| Trade and Market Access | `trade_and_market_access` | WTO — https://www.wto.org/ ; FAO — https://www.fao.org/ | Agricultural trade, market access, food standards and trade policy |
| Governance and Standards | `governance_and_standards` | Codex Alimentarius — https://www.fao.org/fao-who-codexalimentarius/ ; WOAH — https://www.woah.org/ ; IPPC — https://www.ippc.int/ | Food standards, animal health standards, plant health and governance |

## Taxonomy rules
- The 12 domain IDs in `domain_catalog.py` are the stable CORE identifiers.
- An organization can be relevant to multiple domains; this does not create duplicate domain IDs.
- Provider APIs, endpoint catalogues and authentication belong to the separate API ecosystem.
- National agencies and jurisdiction-specific regulators may supplement these global sources; they should be added as scoped references rather than silently treated as universal authorities.

## Related official API catalogue
The API counterpart maintains provider API documentation separately: `backend/api/global_ecosystem/global_api_ecosystem/global_agriculture_food_natural_resources_human_animal_api_ecosystem/`.
