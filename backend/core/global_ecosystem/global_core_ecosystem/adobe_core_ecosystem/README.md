# ADOBE CORE ECOSYSTEM

**Parent:** GLOBAL CORE ECOSYSTEM  
**Provider:** Adobe  
**Root:** `backend/core/global_ecosystem/global_core_ecosystem/adobe_core_ecosystem/`

## Purpose
Adobe Core is the provider-level control plane and catalog for Adobe product-family identities, capability metadata, domain classification, lifecycle, policy boundaries, dependency references and readiness.

## Canonical shared entry points
- `manager.py`: stable Python manager for status, product/domain discovery and dependency metadata.
- `manager.php`: PHP interoperability facade using the shared result contract.
- `catalog.py`: canonical Adobe product-family catalog (32 product families).
- `domain_catalog.py`: domain inventory and coverage summary derived from the catalog, plus provider governance.
- `domain_runtime.py`: reusable read-only manager for each catalog domain.
- `contracts.py`: tenant context, secret references, readiness and result contracts.
- `policy.py`: metadata policy guardrails (not provider authorization).
- `module_service.py`: shared product Core facade.
- `orchestrator.py`: product discovery, domain inventory, health and dependency metadata.
- `service.py`: public ecosystem status.
- `test_adobe_core_ecosystem.py`: structural and behavior tests.
- `test_official_adobe_catalogs.py`: official product/API catalog and source-registry tests.
- `tests/`: additional source-registry unit tests.

## Domain coverage and package reconciliation
The canonical catalog currently registers 32 product families. The domain inventory adds one provider-governance domain, for 33 logical domains total.

A main-branch directory audit on 2026-12-18 found 122 direct-child product-named directories (excluding the `php/` and `tests/` support directories). Only 32 of those directories are referenced by the canonical `catalog.py` module mapping; the other 90 require an explicit classification as an official product package, a subproduct/edition, a technical/shared domain, a duplicate, or an obsolete scaffold. They must not be treated as canonical catalog products merely because a folder exists. Do not delete or merge them until that reconciliation is reviewed.

## Official-data boundary
Adobe factual/product data must come from the Adobe first-party source allowlist in `adobe_official_data_sources.json`. GitHub is code hosting and CI only; it is not an Adobe product-data authority. Partner listings must remain separate from Adobe-owned products.

## Layer boundaries
Core owns identity, metadata, policy, lifecycle and readiness. API owns OAuth, SDK/HTTP transport and provider endpoints. Storage owns files/objects; Database owns structured persistence; Runtime/Engine owns jobs and execution; Application/UI owns user workflows.

Catalog registration, API-family mapping or scaffold presence does not prove entitlement, authorization, live connectivity or production readiness. No live Adobe connection is claimed.
