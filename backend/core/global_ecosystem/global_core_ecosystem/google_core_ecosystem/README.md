# GOOGLE CORE ECOSYSTEM

**Parent:** GLOBAL CORE ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/`

## Responsibility

The provider-level Core layer owns Google's product identity, canonical product registration, domain classification, capability metadata, lifecycle and policy boundaries. It does not perform Google API calls or claim that a product is connected.

## Four-layer architecture

1. **GOOGLE CORE ECOSYSTEM** — canonical identity, taxonomy, contracts and policy.
2. **GOOGLE API ECOSYSTEM** — verified API contracts, authentication and transport adapters.
3. **GOOGLE ENGINE ECOSYSTEM** — execution, processing and database-engine/runtime operations.
4. **GOOGLE STORAGE ECOSYSTEM** — persistent records, objects, files, snapshots, backups and storage metadata.

All four layers represent the same Google provider and must align product identifiers. They are separate responsibility boundaries, not four copies of the same catalog and not a mandatory linear request sequence.

## Product structure

Each product is a direct child folder named `google_<product_slug>_core_ecosystem/`. Its product-level entry points are `manager.py` and `manager.php`. Existing correct product files and submodules remain in place; do not create parallel product trees or rename established import paths without migration tests.

## Root responsibilities

- `manager.py` — provider-level Python entry point.
- `catalog.py` and `product_catalog.py` — provider and offering registries.
- `product_ecosystem_index.json` — canonical shared product inventory and product-to-API reference metadata.
- `domain_catalog.py` and `domain_runtime.py` — logical classification across the 19 responsibility domains.
- `contracts.py`, `policy.py`, `orchestrator.py` and `service.py` — shared contracts, policy, discovery and runtime status.

## Contract rules

Product managers expose identity and catalog metadata only unless a capability is explicitly implemented and tested. Python and PHP metadata must remain equivalent. Catalog registration is not a live connection, API entitlement, or proof of an executable capability. Keep secrets and provider credentials out of Core metadata.

## Official references

- [Google for Developers](https://developers.google.com/)
- [Google Cloud products](https://cloud.google.com/products)
- [Google Workspace developer products](https://developers.google.com/workspace/products)
