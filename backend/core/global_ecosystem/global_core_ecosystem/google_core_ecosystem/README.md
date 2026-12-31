# GOOGLE CORE ECOSYSTEM

**Parent:** GLOBAL CORE ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/`

## Responsibility
The provider-level Core layer owns Google's product identity, canonical product registration, domain classification, capability metadata, lifecycle and policy boundaries. It does not perform Google API calls or claim that a product is connected.

## Coverage checked on 31 December 2026

| Source | Records | Scope |
| --- | ---: | --- |
| [Google products](https://about.google/products/) | 109 | Unique directory labels across three filters, each mapped to one folder |
| [Google Cloud reference](https://docs.cloud.google.com/docs/product-list) | 181 | Documentation entries on the page updated 4 December 2026 |
| [Runtime catalogue](product_ecosystem_index.json) | 129 | Local product IDs including historical products |

These lists overlap. Google Cloud documentation also includes tools. A directory entry alone does not establish capabilities, eligibility or live access.

## Policy sources

- [Google privacy and terms](google_master_governance_core_ecosystem/README.md)
- [Google API, OAuth and Cloud terms](google_provider_governance_core_ecosystem/README.md)

Both directories contain only indexes of official Google links. The local provider manager is in [provider_governance.py](provider_governance.py). Use the work map's `manager_module` for Python imports and `core_path` for the corresponding directory.

## Seven-layer responsibility map
1. **CORE** — canonical product identity, taxonomy, offering metadata, contracts and policy.
2. **API** — official API surfaces, versioned contracts, authentication and transport adapters.
3. **DATABASE** — database-provider and database-specific data access boundaries.
4. **STORAGE** — durable records, objects, files, snapshots, backups and storage metadata.
5. **ENGINE** — execution, processing, dispatch and runtime operations.
6. **SERVER** — hosting, deployment, networking, observability and server operations.
7. **CLOUD** — Google Cloud product catalogue and cloud integration boundary.

These are repository-defined responsibilities, not Google's published internal architecture. They share stable product identifiers but are not seven copies of one catalog and do not form a mandatory linear request sequence.

## Product structure
Each official directory-listed product has its own direct-child folder named `google_<product_slug>_core_ecosystem/`. Existing correct product files and submodules remain in place; do not create parallel product trees or rename established import paths without migration tests.

## Root responsibilities
- `manager.py` — provider-level Python entry point.
- `catalog.py` and `product_catalog.py` — provider and offering registries.
- `product_ecosystem_index.json` — canonical shared product inventory and product-to-API reference metadata.
- `domain_catalog.py` and `domain_runtime.py` — logical classification across responsibility domains.
- `contracts.py`, `policy.py`, `orchestrator.py` and `service.py` — shared contracts, policy, discovery and runtime status.
- [Naming and routing](../GOOGLE_CORE_NAMING_STANDARD.md) and [historical reports](../google_core_audit/).

## Contract rules
Product managers expose identity and catalog metadata only unless a capability is explicitly implemented and tested. Python and PHP metadata must remain equivalent where both interfaces are part of the contract. Catalog registration is not a live connection, API entitlement, or proof of an executable capability. Keep secrets and provider credentials out of Core metadata.

## Official references
- [Google products and services](https://about.google/products/)
- [Google for Developers](https://developers.google.com/products)
- [Google Cloud products](https://cloud.google.com/products)
- [Google Workspace developer products](https://developers.google.com/workspace/products)
