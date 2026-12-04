# GOOGLE CORE ECOSYSTEM

**Parent:** GLOBAL CORE ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/`

## Responsibility
The provider-level Core layer owns Google's product identity, canonical product registration, domain classification, capability metadata, lifecycle and policy boundaries. It does not perform Google API calls or claim that a product is connected.

## Official product coverage — 2026-12-04 snapshot
- Official Google Products Directory entries: **109** deduplicated display names.
- Dedicated exact-name Core package folders: **109/109**.
- Current Core package directories overall: **229** (includes additional product, service, family, domain, shared and technical packages).
- Newly added independent package folders in PR #723: **42**, each with README, product manifest, Python manager and PHP manager.
- Existing exact-match packages preserved: **67**; their richer internals are not overwritten.
- Product-specific source research and identical file parity across all 109 packages remain separate verification tasks.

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
- `google_core_product_package_coverage_audit.json` — official directory to package-folder reconciliation.

## Contract rules
Product managers expose identity and catalog metadata only unless a capability is explicitly implemented and tested. Python and PHP metadata must remain equivalent where both interfaces are part of the contract. Catalog registration is not a live connection, API entitlement, or proof of an executable capability. Keep secrets and provider credentials out of Core metadata.

## Official references
- [Google products and services](https://about.google/products/)
- [Google for Developers](https://developers.google.com/products)
- [Google Cloud products](https://cloud.google.com/products)
- [Google Workspace developer products](https://developers.google.com/workspace/products)
