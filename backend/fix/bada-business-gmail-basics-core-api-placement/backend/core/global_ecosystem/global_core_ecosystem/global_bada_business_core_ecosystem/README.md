# GLOBAL BADA BUSINESS CORE ECOSYSTEM

Global Bada Business CORE owns business-domain capability contracts and child ecosystem classification. It also provides a read-only manager facade for the external Bada Business provider link registry.

## Provider link catalogue

- Python manager: `manager.py`
- PHP manager: `manager.php`
- Canonical source of truth: `backend/global_ecosystem/global_bada_business_ecosystem/links/bada_business_link_registry.json`
- Registry loader: `backend/global_ecosystem/global_bada_business_ecosystem/links/link_registry.py`

The CORE manager exposes official website pages, product/event destinations, owner referral URLs, Community course URLs and app links. It does not duplicate or independently edit provider link records. URL presence is not proof of current availability, entitlement, endorsement or API access. The LFP destination is retained as a historical/closed reference, not an active offer.

## Community course link packages

- `community_49_gmail_basics/` — GMAIL BASICS (Course ID 49) dedicated CORE package with Python/PHP read-only managers; canonical URL remains in the shared provider link registry.

## Child CORE packages

- `global_vasudhaiva_kutumbakam_sanatan_dharma_bharat_world_culture_service_work_business_core_ecosystem/` — Bada Business-facing cultural capability discovery and governance for SERVICE, WORK and BUSINESS; reuses canonical Cultural CORE taxonomy and validation, without duplicating cultural knowledge.
- `global_agriculture_food_natural_resources_human_animal_service_work_business_core_ecosystem/` — Agriculture, Food, Natural Resources, Human and Animal business-facing SERVICE / WORK / BUSINESS catalog; consumes the sibling Global Agriculture CORE taxonomy.

## Layer boundaries

CORE provides domain contracts, capability classification, governance and discovery interfaces. Provider-owned facts and live listings must come from canonical resource ecosystems. CORE does not claim live jobs, providers, transactions, or connections unless independently verified.
