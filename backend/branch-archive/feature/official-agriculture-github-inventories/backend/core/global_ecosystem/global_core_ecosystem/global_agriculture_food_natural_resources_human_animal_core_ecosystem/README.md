# GLOBAL AGRICULTURE, FOOD & NATURAL RESOURCES — HUMAN & ANIMAL CORE ECOSYSTEM

**Ecosystem ID:** `GLOBAL-AGRICULTURE-FOOD-NATURAL-RESOURCES-HUMAN-ANIMAL-CORE-ECOSYSTEM`

## Purpose
A cross-domain, global-level CORE control plane for agriculture, food systems, natural resources, water, human communities, animals, fisheries, climate, research, technology, trade and governance.

## Responsibilities
- Canonical domain taxonomy and stable identifiers.
- FAO-source-linked thematic and agricultural-sector discovery inventory.
- Metadata contracts, capability classification and safety policy.
- Read-only discovery, health and dependency metadata.
- Separation of global knowledge/core capabilities from commercial service delivery.

## Official-source inventory
The machine-readable inventory is `official_source_catalog.py`, exposed through the manager's `list_official_topics()`, `get_official_topic()` and `official_source_map()` methods.

Sources:
- FAO Themes: https://www.fao.org/themes/en/
- FAO Biodiversity thematic areas: https://www.fao.org/biodiversity/topics/en
- FAO Agricultural sectors: https://www.fao.org/bioeconomy/thematic-areas/agricultural-subsectors/en

**Taxonomy qualification:** FAO publishes thematic areas, sector resources and topic pages; it does not present one exhaustive, immutable global taxonomy. This inventory is a source-linked classification of those official themes, not a claim that FAO endorses these exact group identifiers or that every subtopic is covered.

## Layer boundary
This CORE package does not itself provide farming, food, veterinary, human, financial, trade or environmental services. It does not claim live data, regulatory approval, provider connectivity or operational readiness. Those belong to separately implemented resource, service, API and business layers.

## Business layer
Commercial service, work and business capabilities are maintained separately at:
`../global_bada_business_core_ecosystem/global_agriculture_food_natural_resources_human_animal_service_work_business_core_ecosystem/`

The business layer consumes this canonical taxonomy; it must not fork or redefine the domain identifiers.

## 2468 master catalog
The master catalog remains the canonical read-only planning source. This package does not append numbered entries or change its target counts.
