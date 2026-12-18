# Adobe Core Implementation Status

**Audit date:** 2026-12-18  
**Branch inspected:** `main`

## Canonical implementation
- Catalog entries: 32 Adobe-related product-family/capability-domain entries.
- Logical domain inventory: 33 (32 catalog entries plus provider governance).
- Root manager: `manager.py` and `get_manager()`.
- PHP interoperability: `manager.php` with `php/AdobeCoreContract.php`.
- Shared domain runtime: `domain_runtime.py`.
- Shared control plane: catalog, contracts, module service, orchestrator, policy and service.
- Actual Python test files: `test_adobe_core_ecosystem.py`, `test_official_adobe_catalogs.py`, and `tests/test_official_source_registry.py`.
- Actual PHP contract test file: `test_adobe_core_ecosystem.php`.

## Package-directory reconciliation
- Direct-child directories: 124.
- Support directories: `php/` and `tests/`.
- Product-named directories: 122.
- Catalog-mapped package directories: 32/32 present.
- Formerly unmapped product-named directories: 90; all 90 have now been individually classified in `ADOBE_CORE_PACKAGE_RECONCILIATION.json`.
- Classification: 54 official catalog product/product-line entries; 14 subproducts or editions; 4 shared capabilities; 2 bundles; 16 versioned/legacy/lifecycle-review entries.
- The 90 folders still contain only identical generic `manager.py` and `manager.php` scaffolds. Classification does not convert these into product implementations.
- 19 folders are explicitly marked for consolidation into canonical parents; the Technical Communication Suite remains a suite reference. Versioned/legacy entries remain separate until lifecycle evidence is verified. No folder was deleted because several represent genuine Adobe products and folder-name matching alone is not a safe deletion basis.
- A fresh main-branch tree audit found seven redundant `.gitkeep` placeholders in mapped package directories; all seven have now been removed. No package directory or implementation file was deleted.
- See `ADOBE_CORE_PACKAGE_RECONCILIATION.json` for the exact folder names and classification.
- The 32 catalog entries include both named Adobe products and shared capability domains. They are not all verified commercial products.
- The 90-folder identity classification is complete; the next cleanup step is consolidating the identified subproducts/capabilities/bundles into canonical parent packages and verifying lifecycle for 16 versioned/legacy entries.

## Data and authority
- The source registry declares `ADOBE_FIRST_PARTY_ONLY` and validates the configured official-source allowlist.
- GitHub is code hosting/CI only, not an Adobe factual-data source.
- Inventory snapshot date and product-catalog snapshot date differ; both remain historical snapshots pending a same-window refresh. The official Adobe global and business catalog pages were reachable during the 2026-12-18 audit, but the full datasets have not yet been re-ingested.
- Per-record provenance is incomplete; the inventory is a historical snapshot, not a verified current complete Adobe catalog.

## Runtime and validation status
- Live Adobe connections verified: 0.
- Product-specific entitlements, scopes and production API integrations remain unverified.
- Static source inspection completed for the manager, catalog, domain runtime, source registry, Python/PHP tests and mirrored CI runners.
- Latest GitHub Actions run `50275128444` on main commit `0101435fbf45aead1d3bba6e61555a640949aa53` completed successfully: Adobe Ecosystem Python regression tests, Adobe Ecosystem PHP syntax/contracts, and root-to-backend CI parity all passed. Earlier detailed logs recorded 23 Python tests passed and five PHP suites with zero failures.
- Backend and root CI runners exist at their mirrored global ecosystem paths.
- The master workflow runner commands use those actual paths. Its path filters have now also been corrected to watch the actual nested CI directories.

## Remaining work before final approval
1. Consolidate the 19 explicit alias/subproduct/capability folders into canonical parents; retain Technical Communication Suite as a suite reference. Remove generic managers only after references/tests are migrated.
2. Verify lifecycle and support for the 16 versioned/legacy entries before deciding whether to retain as historical references or retire them.
3. Classify the 32 canonical catalog entries into actual Adobe products versus shared capability domains.
4. Latest Python/PHP CI and root-backend parity jobs are confirmed successful. Rerun after the new reconciliation validation test.
5. Refresh `adobe_product_inventory.json` and `official_product_catalog.py` together from one dated retrieval window. The business-catalog URL is already corrected; do not mark the snapshots refreshed until the full source contents and per-record provenance are captured.
5. Add per-record source IDs, exact URLs, retrieval timestamps and access/licensing status without fabricating missing evidence.

Repository structure and code presence are not runtime validation. A catalog mapping is not proof of endpoint, entitlement or live connectivity.

## 32-entry canonical classification — 2026-12-18
- Classified: 32/32 canonical entries.
- 20: official Adobe products, product families or product services.
- Adobe XD is an official product in maintenance mode; support for existing customers continues, but ongoing feature development has stopped.
- 12: shared platform/capability domains; not standalone commercial products.
- Adobe XD: official product in maintenance mode, based on Adobe's current Help and FAQ.
- Runtime catalog now exposes classification metadata and a regression test checks parity with the reconciliation inventory.
- This is product identity/domain classification only. Product-specific implementation, API entitlement checks, source snapshot refresh and authenticated live connectivity remain separate work.
