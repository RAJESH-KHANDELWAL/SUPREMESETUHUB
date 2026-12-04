# GOOGLE ENGINE ECOSYSTEM

**Parent:** GLOBAL ENGINE ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/`

## Product index

- `product_ecosystem_index.json` — normalized index of the 64 actual ENGINE product namespace folders.
- `product_catalog.py` — read-only product lookup and listing.
- `official_catalog/README.md` — source attribution and evidence rules.
- `manager.py` / `manager.php` — local inventory interfaces.
- `test_product_catalog.py`, `test_manager.py`, `test.py` — offline checks.

The index compares product names against Google's public product directory (76 names in the CORE snapshot). A directory match confirms product identity only; it does not prove an ENGINE-specific technical mapping. All ENGINE technical mappings remain `NOT_YET_VERIFIED`.

## Responsibility

Provider-specific execution and processing boundaries: operation dispatch, runtime lifecycle, job/query execution, transaction coordination, indexing, compute orchestration and verified engine/runtime adapters. A folder is a repository namespace, not proof of an internal Google implementation or live service.

## Layer boundaries

- CORE: identity, shared taxonomy, capabilities, contracts and policy.
- API: verified external API contracts, authentication boundaries, SDK/client adapters and HTTP transport.
- ENGINE: execution, processing and runtime operations.
- SERVER: hosting, deployment, networking and operations.
- STORAGE / DATABASE: persistence and database services, mapped separately.

These are repository-defined technical views, not Google's published architecture taxonomy. Managers report local metadata only; no live connection or remote workload execution is claimed.

## Architecture and registries

- `ENGINE_ARCHITECTURE.md`: responsibilities, data flow, package contract, evidence levels and safety boundaries.
- `engine_capability_taxonomy.json`: repository-defined capability vocabulary, not a Google-published taxonomy.
- `product_engine_mapping_matrix.json`: the 64 product namespaces and their current technical evidence status.
- `official_sources/registry.json`: official Google source registry and mapping policy.
- `structure_audit.py`: package-file and central-matrix parity audit.

## Evidence and validation

Technical mappings must cite product-specific official Google documentation and identify the exact capability supported. Keep unsupported mappings pending; do not infer implementation from a product name, API listing or folder existence. Offline tests validate repository contracts only; they do not prove OAuth authorization, API enablement, quota eligibility, live connectivity, remote execution or production readiness.
