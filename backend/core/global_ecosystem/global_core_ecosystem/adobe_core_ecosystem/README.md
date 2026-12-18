# ADOBE CORE ECOSYSTEM

**Parent:** GLOBAL CORE ECOSYSTEM  
**Provider:** Adobe  
**Root:** `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/`

## Purpose
Adobe Core is the provider-level control plane for Adobe product-family identities, capability metadata, domain classification, lifecycle, policy boundaries, dependency references and readiness.

## Canonical shared entry points
- `manager.py`: Python manager for status, product/domain discovery and dependency metadata.
- `manager.php`: PHP interoperability facade using the shared result contract.
- `catalog.py`: canonical catalog of 32 Adobe-related product-family and capability-domain entries.
- `domain_catalog.py`: domain inventory and coverage summary derived from the catalog, plus provider governance.
- `domain_runtime.py`: reusable read-only manager for each catalog domain.
- `contracts.py`: tenant context, secret references, readiness and result contracts.
- `policy.py`: metadata policy guardrails (not provider authorization).
- `module_service.py`: shared Core facade.
- `orchestrator.py`: discovery, domain inventory, health and dependency metadata.
- `service.py`: public ecosystem status.
- `test_adobe_core_ecosystem.py`: structural and behavior tests.
- `test_official_adobe_catalogs.py`: official product/API catalog and source-registry tests.
- `tests/`: additional source-registry unit tests.

## Package reconciliation — main branch, 2026-12-18
- 125 direct-child directories exist after adding `adobe_provider_governance_core_ecosystem/`: 122 product-named folders, `php/`, `tests/`, and the provider-governance package.
- The catalog maps 32 canonical entries to 32 existing package directories.
- 90 additional product-named folders are not mapped by the canonical catalog.
- Inspection of all 90 unmapped folders found the same two generic files in each: `manager.py` and `manager.php`. Their file blob hashes are identical across these folders; these are generic manager-only scaffolds, not independently implemented product packages.
- One of those 90 folders also contained a redundant `.gitkeep`; it has been removed. No product folder was deleted.
- The 32 catalog entries themselves mix named Adobe products with cross-product capability domains (for example accessibility, localization and regional services). They must not all be represented as independently verified commercial products without source-backed classification.
- All 90 unmapped folders have now been classified against Adobe first-party sources in `ADOBE_CORE_PACKAGE_RECONCILIATION.json`; 19 are merge candidates, and lifecycle/versioned entries require a separate lifecycle check before any deletion or consolidation.

## Official-data boundary
Adobe factual/product data must come from the Adobe first-party source allowlist in `adobe_official_data_sources.json`. GitHub is code hosting and CI only; it is not an Adobe product-data authority. Partner listings must remain separate from Adobe-owned products.

## Layer boundaries
Core owns identity, metadata, policy, lifecycle and readiness. API owns OAuth, SDK/HTTP transport and provider endpoints. Storage owns files/objects; Database owns structured persistence; Runtime/Engine owns jobs and execution; Application/UI owns user workflows.

Catalog registration, API-family mapping or scaffold presence does not prove entitlement, authorization, live connectivity or production readiness. No live Adobe connection is claimed.

## Classification of all 32 canonical entries — 2026-12-18
- All 32 canonical catalog entries are now individually classified and recorded in `ADOBE_CORE_PACKAGE_RECONCILIATION.json`.
- 20 entries are official Adobe products, product families or product services; Adobe XD is included as an official product in maintenance mode.
- 12 entries are shared platform/capability domains (for example Admin Console, identity, licensing, developer platform, accessibility, localization, security and regional metadata); these are not represented as standalone commercial products.
- Adobe XD is marked `OFFICIAL_PRODUCT_MAINTENANCE_MODE`; Adobe confirms continued support for existing customers but no ongoing feature development.
- Runtime catalog records now expose `classification`, `official_status` and `standalone_product`. These remain metadata scaffolds, not live product integrations.


## Provider governance package — Google parity
- Matching package: `google_core_ecosystem/google_provider_governance_core_ecosystem/`.
- Adobe equivalent: `adobe_provider_governance_core_ecosystem/`.
- Files intentionally mirror Google's three-file package surface: `README.md`, `__init__.py`, and `manager.py`.
- The Adobe manager delegates to `AdobeCoreDomainManager("PROVIDER_GOVERNANCE")`; it is a read-only discovery facade and does not call Adobe APIs.
- Product-specific implementation remains in the canonical `adobe_*_core_ecosystem/` packages. OAuth/API transport, storage, database, runtime and UI remain in their dedicated layers.
