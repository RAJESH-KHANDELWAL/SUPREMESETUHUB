# GOOGLE CORE ECOSYSTEM

**Parent:** GLOBAL CORE ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/`

## Responsibility

The provider-level Core layer owns Google's product identity, canonical product registration, domain classification, capability metadata, lifecycle and policy boundaries. It does not perform Google API calls or claim that a product is connected.

## Keep the three inventories separate

The repository currently maintains three distinct, source-scoped counts. They must not be added together or described as Google's universal product total.

| Inventory | Verified snapshot count | Meaning |
|---|---:|---|
| Google Products Directory | **109** | Exact display names deduplicated across the official directory's overlapping filters; source index: `backend/global_ecosystem/google_ecosystem/google_official_data/google_products_folder_index.json` |
| Canonical Google offering inventory | **129** | Repository's canonical product/service offering records in `product_ecosystem_index.json`; not the same scope as the consumer/business/developer directory |
| CORE package folders | **229** | Direct-child folders ending in `_core_ecosystem`; includes official-directory packages, canonical offering packages and additional family/domain/shared/technical packages |

Crosswalk verified against the current MASTER branch:

- **109/109** official directory entries have their mapped direct-child CORE package folder.
- **129/129** canonical offering records map to a direct-child CORE package folder.
- The two inventories overlap on **49** package folders.
- **60** official-directory package folders are not entries in the 129-record canonical offering inventory.
- **80** canonical offering folders are not entries in the 109-name official directory snapshot.
- **40** additional `*_core_ecosystem` folders are outside the union of those two inventories and require explicit classification; do not silently count them as additional official directory products.

The official directory snapshot date is **2026-12-04**. Its count is a dated source snapshot, not a complete lifetime or all-products total.

## Root structure

- Direct-child directories: **234**.
- Direct-child files: **31** on this PR branch (**30** before this PR added `ROOT_AUDIT_REPORT.md`).
- Product/family/domain package-shaped directories: **229** (`*_core_ecosystem`).
- Shared/support directories: **5** — `google_official_data/`, `identity/`, `official_catalog/`, `registry/`, and `tests/`.

The five non-package support directories are not additional entries in either product inventory. Their contents are direct files within each support directory. `google_php_core_ecosystem/` is also a technical PHP-contract support package, even though its name matches the `_core_ecosystem` suffix; it must not be counted as a standalone Google product.

## Seven-layer responsibility map

1. **CORE** — canonical product identity, taxonomy, offering metadata, contracts and policy.
2. **API** — official API surfaces, versioned contracts, authentication and transport adapters.
3. **DATABASE** — database-provider and database-specific data access boundaries.
4. **STORAGE** — durable records, objects, files, snapshots, backups and storage metadata.
5. **ENGINE** — execution, processing, dispatch and runtime operations.
6. **SERVER** — hosting, deployment, networking, observability and server operations.
7. **CLOUD** — Google Cloud product catalogue and cloud integration boundary.

These are repository-defined responsibilities, not Google's published internal architecture. They share stable product identifiers but are not seven copies of one catalog and do not form a mandatory linear request sequence.

## Root responsibilities

- `manager.py` — provider-level Python entry point and read-only orchestration facade.
- `manager.php` — PHP interoperability facade; it is not a second live runtime.
- `catalog.py` — provider-level family catalog.
- `product_catalog.py` — classification of canonical offerings into Core families.
- `product_ecosystem_index.json` — canonical 129-record offering inventory and product-to-API reference metadata.
- `official_directory_catalog.py` — 109-name official Products Directory snapshot, kept in parity with the canonical source index.
- `domain_catalog.py` and `domain_runtime.py` — 19 logical Core domains.
- `contracts.py`, `policy.py`, `orchestrator.py`, `runtime.py` and `service.py` — shared contracts, policy, discovery and runtime composition.
- `google_core_product_package_coverage_audit.json` — source-to-folder crosswalk and coverage counts.

## Contract rules

Product managers expose identity and catalog metadata only unless a capability is explicitly implemented and tested. Python and PHP metadata must remain equivalent where both interfaces are part of the contract. Catalog registration is not a live connection, API entitlement, or proof of an executable capability. Keep secrets and provider credentials out of Core metadata.

## Official references

- [Google products and services](https://about.google/products/)
- [Google for Developers](https://developers.google.com/products)
- [Google Cloud products](https://cloud.google.com/products)
- [Google Workspace developer products](https://developers.google.com/workspace/products)
