# GLOBAL AGRICULTURE, FOOD & NATURAL RESOURCES — HUMAN & ANIMAL CORE ECOSYSTEM

**Ecosystem ID:** `GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-CORE-ECOSYSTEM`

## Purpose
A cross-domain, global-level CORE control plane for agriculture, food systems, natural resources, water, human communities, animals, fisheries, climate, research, technology, trade and governance.

## Responsibilities
- Canonical internal domain taxonomy and stable identifiers.
- Source-backed official-domain inventory, with FAO thematic areas kept separate from FAOSTAT statistical data domains.
- Metadata contracts, capability classification and safety policy.
- Read-only discovery, health and dependency metadata.
- Separation of global knowledge/core capabilities from commercial service delivery.

## Official source inventory
See [OFFICIAL_DOMAIN_INVENTORY.md](OFFICIAL_DOMAIN_INVENTORY.md). The machine-readable inventory is maintained in `official_domain_catalog.py` and exposed by `manager.py` through `official_inventory()`, `list_official_fao_thematic_areas()` and `list_official_faostat_domains()`.

Sources:
- FAO Main Topics / Thematic Areas of Work: https://www.fao.org/themes/en
- FAOSTAT: https://www.fao.org/faostat/en/
- FAOSTAT domain reference: https://www.fao.org/family-farming/data-sources/en/

The FAO thematic areas and FAOSTAT data domains are distinct official source classifications; this repository does not merge them into a purported FAO master taxonomy. Internal domain IDs remain stable and repository-owned.

## Layer boundary
This CORE package does not itself provide farming, food, veterinary, human, financial, trade or environmental services. It does not claim live data, regulatory approval, provider connectivity or operational readiness. Those belong to separately implemented resource, service, API and business layers.

## Business layer
Commercial service, work and business capabilities are maintained separately at:
`../global_bada_business_core_ecosystem/global_agriculture_food_natural_resources_human_animal_service_work_business_core_ecosystem/`

The business layer consumes this canonical taxonomy; it must not fork or redefine the domain identifiers.

## 2468 master catalog
The master catalog remains the canonical read-only planning source. This package does not append numbered entries or change its target counts.
