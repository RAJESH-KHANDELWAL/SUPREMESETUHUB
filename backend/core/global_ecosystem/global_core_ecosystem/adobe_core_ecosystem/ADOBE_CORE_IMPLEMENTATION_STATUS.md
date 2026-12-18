# Adobe Core Implementation Status

**Audit date:** 2026-12-18  
**Branch inspected:** `main`

## Canonical implementation
- Canonical catalog product families: 32, derived from `catalog.py`.
- Logical domain inventory: 33 (32 product families plus provider governance).
- Root manager: `manager.py` and `get_manager()`.
- PHP interoperability: `manager.php` with `php/AdobeCoreContract.php`.
- Shared domain runtime: `domain_runtime.py`.
- Shared control plane: catalog, contracts, module service, orchestrator, policy and service.
- Actual Python test files: `test_adobe_core_ecosystem.py`, `test_official_adobe_catalogs.py`, and `tests/test_official_source_registry.py`.
- Actual PHP contract test file: `test_adobe_core_ecosystem.php`.

## Package-directory reconciliation
- Direct-child directories under the Adobe Core root: 124.
- Support directories: `php/` and `tests/`.
- Product-named directories: 122.
- Product-family package directories mapped by the canonical catalog: 32/32 present.
- Additional product-named directories not mapped by the canonical catalog: 90.
- The 90 additional directories are not yet classified against official Adobe product identities, editions/subproducts, shared technical responsibilities, duplicates or obsolete scaffolds. They must not be called verified product coverage, and none should be deleted or merged without classification and migration tests.

## Data and authority
- The source registry declares `ADOBE_FIRST_PARTY_ONLY` and validates the configured official-source allowlist.
- GitHub is code hosting/CI only, not an Adobe factual-data source.
- Inventory snapshot date and product-catalog snapshot date currently differ; the business-catalog URL in the inventory is stale.
- Per-record provenance is incomplete; the inventory is a historical snapshot, not a verified current complete Adobe catalog.

## Runtime and validation status
- Live Adobe connections verified: 0.
- Product-specific entitlements, scopes and production API integrations remain unverified.
- Static source inspection completed for the manager, catalog, domain runtime, source registry, Python/PHP tests and mirrored CI runners.
- Python and PHP tests have **not** been executed in this audit; no pass result is claimed.
- Canonical CI runners exist at `backend/continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem/` and `continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem/`.
- The Adobe master workflow previously referenced incorrect shallower paths. Its runner paths have now been corrected; the resulting GitHub Actions run must still complete successfully before CI is marked passed.

## Remaining work before final approval
1. Reconcile the 90 additional product-named directories against official Adobe sources and the 32-family canonical catalog.
2. Execute the corrected Adobe Python/PHP CI workflow and inspect all job results.
3. Correct the stale business-catalog source URL and refresh both catalog snapshots together.
4. Add per-record source IDs, exact URLs, retrieval timestamps and access/licensing status without fabricating missing evidence.
5. Reconcile product package ownership, documentation and tests after the source-backed product map is approved.

Repository structure and code presence are not runtime validation. A catalog mapping is not proof of endpoint, entitlement or live connectivity.
