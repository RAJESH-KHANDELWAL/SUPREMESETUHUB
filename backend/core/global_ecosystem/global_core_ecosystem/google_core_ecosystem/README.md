# GOOGLE CORE ECOSYSTEM

**Parent:** GLOBAL CORE ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/`

## Responsibility

The provider-level Core layer owns Google's product identity, canonical product registration, domain classification, capability metadata, lifecycle and policy boundaries. It does not perform Google API calls or claim that a product is connected.

## Six-layer architecture

1. **GOOGLE CORE ECOSYSTEM** — canonical provider/product identity, stable identifiers, domain taxonomy, capability declarations, contracts, policy and lifecycle metadata.
2. **GOOGLE API ECOSYSTEM** — official API discovery, verified API contracts, authentication boundaries, SDK/client adapters, transport, request/response normalization, quotas and API-specific errors.
3. **GOOGLE ENGINE ECOSYSTEM** — execution, compute, job scheduling, processing, dispatch, query execution and runtime coordination.
4. **GOOGLE STORAGE ECOSYSTEM** — durable objects, files, blocks, snapshots, backups, replication targets, retention and storage metadata.
5. **GOOGLE DATABASE ECOSYSTEM** — data models, schemas, repositories, queries, indexes, transactions, migrations and consistency.
6. **GOOGLE SERVER ECOSYSTEM** — hosting infrastructure, nodes, operating systems/runtimes, deployment, networking, process lifecycle, health, scaling and availability.

These are six independent ownership boundaries and a navigation order, not a mandatory linear request pipeline. They share stable Google product identifiers and interact only through explicit contracts. A product may use only the layers relevant to its documented capabilities. Catalog presence does not prove API enablement, authorization, execution, persistence, provisioning or live connectivity.

**Canonical cross-layer architecture:** `backend/global_ecosystem/google_ecosystem/GOOGLE_PROVIDER_ARCHITECTURE.md`  
**Provider manifest:** `backend/global_ecosystem/google_ecosystem/provider_manifest.json`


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
