# GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL CORE ECOSYSTEM

**Ecosystem ID:** `GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-CORE-ECOSYSTEM`

**Canonical subject name:** `GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL`

**API counterpart:** `GLOBAL AGRICULTURE FOOD & NATURAL RESOURCES HUMAN ANIMAL API ECOSYSTEM`

## Purpose
The canonical global CORE taxonomy and governance layer for agriculture, food systems, natural resources, water, human communities, animals, fisheries, climate, research, technology, trade and standards.

## Canonical domain inventory

The stable domain IDs are defined in `domain_catalog.py`. The 12 top-level domains are:
1. Agriculture and Farming — `agriculture_and_farming`
2. Food Systems — `food_systems`
3. Natural Resources — `natural_resources`
4. Water and Irrigation — `water_and_irrigation`
5. Human and Communities — `human_and_communities`
6. Animal and Livestock — `animal_and_livestock`
7. Fisheries and Aquaculture — `fisheries_and_aquaculture`
8. Climate and Environment — `climate_and_environment`
9. Research and Knowledge — `research_and_knowledge`
10. Technology and Innovation — `technology_and_innovation`
11. Trade and Market Access — `trade_and_market_access`
12. Governance and Standards — `governance_and_standards`

The official-source mapping and domain boundaries are maintained in [OFFICIAL_DOMAIN_INVENTORY.md](OFFICIAL_DOMAIN_INVENTORY.md). This is a curated mapping to authoritative organizations and standards, not a claim that one institution owns every domain or that the list is exhaustive.

## Responsibilities
- Own stable domain taxonomy and identifiers.
- Define metadata contracts, capability classification and safety policy.
- Provide read-only discovery, health and dependency metadata.
- Keep global knowledge/core capabilities separate from API adapters and commercial service delivery.
- Maintain a source-linked official domain inventory without duplicating provider API implementation.

## Layer boundaries
- The CORE is the taxonomy and governance source of truth; it does not itself deliver farming, food, veterinary, human, financial, trade or environmental services.
- The dedicated API counterpart catalogs external data/API providers. API connectivity and authentication remain in that API/integration layer.
- The business/service layer consumes this taxonomy and must not fork or redefine its domain identifiers.
- No live data, regulatory approval, provider connectivity or operational readiness is implied.

## Related ecosystems
- API: `backend/api/global_ecosystem/global_api_ecosystem/global_agriculture_food_natural_resources_human_animal_api_ecosystem/`
- Business: `../global_bada_business_core_ecosystem/global_agriculture_food_natural_resources_human_animal_service_work_business_core_ecosystem/`

## Master catalog
The 2468 master catalog remains the canonical read-only planning source. This package does not append numbered entries or change its target counts.
