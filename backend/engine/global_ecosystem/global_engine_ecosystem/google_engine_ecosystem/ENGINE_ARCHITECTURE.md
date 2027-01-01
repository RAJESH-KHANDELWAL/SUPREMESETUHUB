# GOOGLE ENGINE ECOSYSTEM — Architecture and Operating Contract

## Purpose
This repository layer is a provider-specific, local metadata and execution-boundary model for Google-related product namespaces. It is a SUPREMESETUHUB engineering taxonomy. Google does not publish CORE/API/ENGINE/SERVER/STORAGE/DATABASE as one universal product taxonomy.

## Canonical path
`backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/`

## Responsibilities
1. **Discovery and catalog intake** — accept source-attributed product/API metadata from CORE and API; preserve source IDs, API IDs and API versions as separate identifiers.
2. **Identity and normalization** — normalize stable keys, names, versions and documented capability labels without inventing equivalence.
3. **Evidence validation** — validate source ownership, HTTPS URLs, required metadata, timestamps, provenance and explicit product/API relationships.
4. **Planning and dispatch boundary** — prepare typed operation descriptors and route only to adapters whose contracts are explicitly registered.
5. **Lifecycle and orchestration** — define local job, task, dependency, retry and state-transition contracts. This repository layer does not imply Google internal orchestration.
6. **Observability and diagnostics** — standardize local status, validation errors, audit output and test reporting.
7. **Policy and safety boundary** — keep credentials, scopes, quotas, data handling and eligibility as explicit policy metadata; never infer authorization from product presence.

## Data flow
`CORE identity/catalogue → API contract/discovery → ENGINE validation/normalization/planning → registered adapter boundary`.
Persistence belongs to STORAGE/DATABASE; hosting and deployment belong to SERVER/CLOUD. Cross-layer references must use stable IDs and explicit provenance, not copied assumptions.

## Direct product package contract
Each direct `google_*_engine_ecosystem/` package should contain:
- `README.md` — scope, source evidence and known limitations.
- `catalog_scope.json` — product identity, source URLs and mapping status.
- `manager.py` and `manager.php` — local metadata facade only unless a separately reviewed adapter is implemented.

The provider-level `test_product_packages.py` checks each indexed product by folder.
Keep product-specific cases in their package when the shared tests cannot express them.

The root `structure_audit.py` checks package/file parity. Missing evidence is reported as pending; it must not be silently filled with guessed engine internals.

## Evidence levels
- `SOURCE_LISTED_NOT_TECHNICALLY_MAPPED`: an official source confirms the product exists, but does not substantiate an ENGINE mapping.
- `OFFICIAL_TECHNICAL_EVIDENCE_FOUND`: product-specific official technical documentation explicitly supports the mapped capability; include exact source URL and evidence statement in the package.
- `REPOSITORY_CONTRACT_ONLY`: a local interface or test exists, with no claim about Google's implementation.
- `LIVE_INTEGRATION_VERIFIED`: only after a permitted live test with credentials, project configuration and recorded test evidence. Never set by offline tests.

## Safety and truthfulness constraints
- A product folder is a repository namespace, not proof of a Google engine or internal architecture.
- Google API Discovery API IDs and versions are not product counts.
- Do not claim OAuth authorization, API enablement, quota approval, live connectivity, remote execution, deployment or production readiness from metadata-only tests.
- Do not store secrets in catalog files, tests or logs.
- Keep official source URL, access date, source owner and evidence statement with every technical mapping.
- Treat deprecated, preview, region-restricted and edition-gated capabilities explicitly when official sources state them.

## Current inventory snapshot
**Repository snapshot: 2026-12-08.** The Google ENGINE provider root contains **147 direct `*_engine_ecosystem` package directories**: **129 canonical CORE-aligned packages** plus **18 supplemental ENGINE namespaces**. These are repository-defined inventory counts, not an official Google product, API, or internal-engine census.

The product index and mapping matrix each contain 147 unique package records and reconcile with the 147 direct package directories. The current evidence baseline is **135 packages with official technical evidence recorded, 0 packages pending product-specific technical mapping, and 0 verified live integrations**. Official documentation evidence does not by itself prove that a runnable provider adapter, OAuth authorization, or live connection exists.

See `README.md`, `product_ecosystem_index.json`, `product_engine_mapping_matrix.json`, and `structure_audit.py` for the detailed inventory and validation contract.

## Validation
Run the root `test.py` and `structure_audit.py` in the repository's supported package context. Python/PHP runtime success must be reported only from actual workflow output.


Inventory review outcome: 135 packages have official technical API/SDK/partner evidence; 9 products are classified as `NO_PUBLIC_API_DOCUMENTED`; 3 are `PRODUCT_RETIRED_OR_MERGED`; 0 remain unreviewed/pending. These no-API and retired classifications are not counted as API integrations. Verified live connections remain 0.
