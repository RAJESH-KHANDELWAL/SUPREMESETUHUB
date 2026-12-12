# GOOGLE ENGINE ECOSYSTEM

**Parent:** GLOBAL ENGINE ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/`

## Inventory

- **CORE comparison:** 129 canonical catalog records; 229 `*_core_ecosystem` product directories inside `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/` (100 additional folders outside that canonical catalog).
- **API comparison:** 129 canonical product records; 154 `*_api_ecosystem` product directories inside `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/` (25 additional folders outside that canonical catalog).
- **ENGINE inventory:** 147 `*_engine_ecosystem` product directories inside this Google ENGINE provider root, comprising 129 canonical CORE-aligned packages and 18 supplemental namespaces.
- **Counting clarification:** the parent CORE/API layer roots contain 82 and 62 directories respectively, including the `google_core_ecosystem/` and `google_api_ecosystem/` provider roots. Those are not the nested Google product-folder totals.
- CORE and API product IDs match exactly (129/129); all 129 canonical API folders and all 129 canonical CORE folders referenced by their catalogs exist.
- The additional CORE/API folders are retained and documented separately; they are not automatically counted as distinct canonical products or verified API surfaces.
- **129 canonical product packages** aligned to the Google CORE product index and cross-referenced to the Google API product catalog.
- **18 supplemental ENGINE namespaces** retained from the previous inventory where no one-to-one CORE folder identity exists.
- **147 total direct ENGINE package namespaces** in this repository snapshot.
- `product_ecosystem_index.json` — canonical product identity, CORE/API crosswalk and supplemental namespace inventory.
- `product_engine_mapping_matrix.json` — package-level technical evidence and mapping status.
- `structure_audit.py` — package/file, index, matrix and evidence parity audit.

The inventory count is a repository taxonomy count, not an official Google product or API count. CORE/API identity alignment does not imply a product-specific execution engine exists or is implemented.


## Shared product execution registry

- `product_engine_registry.py` provides one catalog-backed execution boundary for all 147 indexed ENGINE namespaces.
- `get_product_engine(product_id, handler=None)` resolves a product from the validated index/mapping pair; handlers are injected by the host.
- Execution is limited to capabilities explicitly listed for that product in the evidence matrix. Products with no documented public API or retired status expose no executable capabilities.
- Unconfigured handlers report `NOT_CONFIGURED`. The registry never infers credentials, remote connectivity, or live integration; `live_connection_verified` remains `false` until a separately authorized live verification is performed.
- `test_product_engine_registry.py` covers 147-product inventory parity, capability gating, handler injection, and offline failure paths.

## Responsibility

ENGINE defines local execution and processing contracts: operation dispatch, runtime lifecycle, job/task orchestration, dependency handling, execution planning, observability and adapter boundaries. Each product namespace is metadata-first until official technical evidence supports a specific capability.

## Layer boundaries

- CORE: identity, shared taxonomy, capabilities, contracts and policy.
- API: external API contracts, authentication boundaries, SDK/client adapters and HTTP transport.
- ENGINE: execution, processing, runtime and orchestration contracts.
- SERVER: hosting, deployment, networking and operations.
- STORAGE / DATABASE: persistence and database services.

These are repository-defined technical views, not Google's published architecture taxonomy.

## Package contract

Every direct product namespace contains `README.md`, `catalog_scope.json`, `manager.py`, `manager.php`, `test_manager.py` and `test.py`. Managers expose local metadata only. Every inventory row has an explicit disposition: documented technical evidence, repository-contract-only, no public product-specific API documented, or retired/merged. A disposition is not proof of a deployed adapter or live connection.

## Evidence policy

- `SOURCE_LISTED_NOT_TECHNICALLY_MAPPED`: identity is in the repository inventory; ENGINE-specific technical capability is not yet evidenced.
- `OFFICIAL_TECHNICAL_EVIDENCE_FOUND`: product-specific official documentation supports the mapped capability.
- `REPOSITORY_CONTRACT_ONLY`: a local contract exists without a claim about Google's implementation.
- `LIVE_INTEGRATION_VERIFIED`: only after a permitted live test with credentials and recorded evidence.
- `NO_PUBLIC_API_DOCUMENTED`: official product/help/developer documentation review did not identify a public API for the stated product-specific capabilities; related platform APIs or partner-only workflows must be scoped separately.
- `PRODUCT_RETIRED_OR_MERGED`: official lifecycle evidence shows the standalone product has been retired or incorporated into a successor; do not claim an active legacy API.

Current reconciled disposition: 135 with official technical evidence, 9 `NO_PUBLIC_API_DOCUMENTED`, 3 `PRODUCT_RETIRED_OR_MERGED`, 0 pending and 0 live integrations. Never infer OAuth authorization, API enablement, quota eligibility, remote execution or production readiness from package presence or offline tests.

## Runtime adapter coverage

- `product_engine_registry.py` provides the shared, catalog-backed execution boundary for all 147 indexed Google ENGINE product namespaces.
- `documented_product_runtime_adapters.py` selects the 132 products whose mapping status is `DOCUMENTATION_ONLY_NO_RUNTIME_ADAPTER_CLAIMED`.
- Each of those 132 product folders contains its own `runtime_adapter.py`, exposing `PRODUCT_ID`, `PACKAGE`, `create_engine()`, `health()` and `execute()`.
- Each adapter resolves its product identity and capability allow-list from the product index and evidence matrix. Undeclared capabilities are rejected.
- Provider transport is supplied only through an explicit host-injected handler. The adapter layer does not create credentials, OAuth grants, API clients, network requests, or provider-side effects by itself.
- A handler-injected `READY` state means only that a handler was supplied. `live_connection_verified` remains `false` until a separate authenticated integration test verifies the provider connection.
- The offline test suite imports all 132 adapters, checks their identity and health state, exercises one declared capability through a fake handler, and confirms undeclared capabilities are rejected.
- CI entry points include `test_documented_product_runtime_adapters.py` in both mirrored Google ENGINE runners.

## Integration completion boundary

The 132 package adapters are **contract-complete scaffolding, not 132 live Google API integrations**. Completing live integrations requires a verified product-specific API surface, supported authentication and scopes, externally supplied credentials or OAuth authorization, a real transport implementation, and provider-backed tests. Products without a supported public API, products with retired APIs, and documentation-only namespaces must remain explicitly classified rather than receiving invented endpoints or false live status.
