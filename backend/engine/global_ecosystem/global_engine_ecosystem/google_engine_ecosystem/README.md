# GOOGLE ENGINE ECOSYSTEM

**Parent:** GLOBAL ENGINE ECOSYSTEM  
**Provider:** Google  
**Root:** `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/`

## Inventory

- **CORE comparison:** 129 canonical catalog records; 229 direct `*_core_ecosystem` package directories (100 additional folders outside that canonical catalog).
- **API comparison:** 129 canonical product records; 154 direct `*_api_ecosystem` package directories (25 additional folders outside that canonical catalog).
- **ENGINE inventory:** 147 direct `*_engine_ecosystem` package directories, comprising 129 canonical CORE-aligned packages and 18 supplemental namespaces.
- CORE and API product IDs match exactly (129/129); all 129 canonical API folders and all 129 canonical CORE folders referenced by their catalogs exist.
- The additional CORE/API folders are retained and documented separately; they are not automatically counted as distinct canonical products or verified API surfaces.
- **129 canonical product packages** aligned to the Google CORE product index and cross-referenced to the Google API product catalog.
- **18 supplemental ENGINE namespaces** retained from the previous inventory where no one-to-one CORE folder identity exists.
- **147 total direct ENGINE package namespaces** in this repository snapshot.
- `product_ecosystem_index.json` — canonical product identity, CORE/API crosswalk and supplemental namespace inventory.
- `product_engine_mapping_matrix.json` — package-level technical evidence and mapping status.
- `structure_audit.py` — package/file, index, matrix and evidence parity audit.

The inventory count is a repository taxonomy count, not an official Google product or API count. CORE/API identity alignment does not imply a product-specific execution engine exists or is implemented.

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

Every direct product namespace contains `README.md`, `catalog_scope.json`, `manager.py`, `manager.php`, `test_manager.py` and `test.py`. Managers expose local metadata only. Product-specific technical mappings remain pending until official source evidence is recorded.

## Evidence policy

- `SOURCE_LISTED_NOT_TECHNICALLY_MAPPED`: identity is in the repository inventory; ENGINE-specific technical capability is not yet evidenced.
- `OFFICIAL_TECHNICAL_EVIDENCE_FOUND`: product-specific official documentation supports the mapped capability.
- `REPOSITORY_CONTRACT_ONLY`: a local contract exists without a claim about Google's implementation.
- `LIVE_INTEGRATION_VERIFIED`: only after a permitted live test with credentials and recorded evidence.

Never infer OAuth authorization, API enablement, quota eligibility, remote execution or production readiness from package presence or offline tests.
