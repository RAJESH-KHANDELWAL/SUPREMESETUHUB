# GOOGLE CORE ECOSYSTEM

**Parent:** GLOBAL CORE ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/`

## Responsibility

The provider-level Core layer owns Google's product identity, canonical product registration, domain classification, capability metadata, lifecycle and policy boundaries. It does not perform Google API calls or claim that a product is connected.

## Repository structure snapshot — 2026-12-05

- Direct folders: **234**.
- Direct files: **29**.
- Direct folders matching the `*_core_ecosystem` naming convention: **229**.
- Official Products Directory entries mapped to expected CORE folders: **109/109**; the other **120** suffix-matching folders are additional candidates requiring classification.
- Candidate product folders with nested directories: **129**.
- Candidate product folders missing at least one of `manager.py` or `manager.php`: **33**.
- Full folder-by-folder evidence: `google_core_folder_audit_2026_12_05.json`.
- Human-readable findings: `GOOGLE_CORE_ROOT_AUDIT_2026_12_05.md`.

## Official catalogue scope

The official Google Products Directory snapshot retrieved 2026-12-04 has 76 entries in **For all**, 27 in **For business**, and 19 in **For developers**. These filters overlap; the exact-display-name union is **109**. CORE's `official_directory_catalog.py` models all three filters and their union. This is a dated directory snapshot, not Google's complete product universe. Cloud documentation references, API versions, SDK packages, product families and commercial offerings use different counting units and must not be added together.

Official directory listing proves catalogue membership only. It does not prove public API availability, commercial availability, entitlement, regional availability, live connection or implementation completeness.

## Seven-layer responsibility map

1. **CORE** — canonical product identity, taxonomy, offering metadata, contracts and policy.
2. **API** — official API surfaces, versioned contracts, authentication and transport adapters.
3. **DATABASE** — database-provider and database-specific data access boundaries.
4. **STORAGE** — durable records, objects, files, snapshots, backups and storage metadata.
5. **ENGINE** — execution, processing, dispatch and runtime operations.
6. **SERVER** — hosting, deployment, networking, observability and server operations.
7. **CLOUD** — Google Cloud product catalogue and cloud integration boundary.

These are repository-defined responsibilities, not Google's published internal architecture. They share stable product identifiers but are not seven copies of one catalog and do not form a mandatory linear request sequence.

## Product folder standard

Each verified product/service package has its own direct-child folder named `google_<product_slug>_core_ecosystem/`. Product folders must contain direct files only; do not create nested subdirectories inside a product folder. Every verified product package must include `manager.py` and `manager.php`. Add product-specific README, manifest, contracts, policy metadata and tests as applicable.

Do not classify a category, shared/internal module, legacy alias, API version, SDK package or feature as a separate product without evidence. Do not overwrite richer implementations with generic scaffolds.

## Root responsibilities

- `manager.py` — provider-level Python entry point.
- `manager.php` — provider-level PHP facade.
- `catalog.py` and `product_catalog.py` — provider and offering registries.
- `product_ecosystem_index.json` — canonical shared product inventory and product-to-API reference metadata.
- `domain_catalog.py` and `domain_runtime.py` — logical classification across responsibility domains.
- `contracts.py`, `policy.py`, `orchestrator.py` and `service.py` — shared contracts, policy, discovery and runtime status.
- `google_core_product_package_coverage_audit.json` — existing official directory to package-folder reconciliation.
- `google_core_folder_audit_2026_12_05.json` — current structural audit evidence.

## Contract rules

Product managers expose identity and catalog metadata only unless a capability is explicitly implemented and tested. Python and PHP metadata must remain equivalent where both interfaces are part of the contract. Catalog registration is not a live connection, API entitlement, or proof of an executable capability. Keep secrets and provider credentials out of Core metadata.

## Official references

- [Google products and services](https://about.google/products/)
- [Google for Developers](https://developers.google.com/products)
- [Google Cloud products](https://cloud.google.com/products)
- [Google Workspace developer products](https://developers.google.com/workspace/products)
