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
- Direct-child directories after alias consolidation: 106.
- Product-named directories after alias consolidation: 103.
- Support directories: `php/` and `tests/`.
- Provider governance package: `adobe_provider_governance_core_ecosystem/` (three files, matching Google's provider-governance package surface).
- Catalog-mapped package directories: 32/32 present.
- Formerly unmapped product-named directories: 90; 19 alias folders have been consolidated, leaving 71 classified manager-only scaffolds.
- Remaining 71 scaffold classifications: 49 product/product-line entries; 4 subproducts/editions; 1 shared capability; 1 bundle; 16 versioned/legacy/lifecycle-review entries.
- The 90 folders still contain only identical generic `manager.py` and `manager.php` scaffolds. Classification does not convert these into product implementations.
- 19 alias/subproduct/capability folders have been consolidated into canonical parent packages. Their identities and source evidence are preserved in `ADOBE_PRODUCT_ALIAS_REGISTRY.json`; the 19 removed directories contained only identical generic `manager.py`/`manager.php` scaffolds. Photoshop Elements 2027 remains distinct from the combined Elements bundle alias. The 16 versioned/legacy/lifecycle-review entries remain separate for the next lifecycle audit.
- A fresh main-branch tree audit found seven redundant `.gitkeep` placeholders in mapped package directories; all seven have now been removed. No package directory or implementation file was deleted.
- See `ADOBE_CORE_PACKAGE_RECONCILIATION.json` for the exact folder names and classification.
- The 32 catalog entries are classified: 20 official product/product-family/service identities (including Adobe XD in maintenance mode) and 12 shared platform/capability domains.
- The 90-folder identity classification is complete; 19 aliases are consolidated and 16 versioned/legacy/lifecycle-review entries remain for lifecycle verification.

## Data and authority
- The source registry declares `ADOBE_FIRST_PARTY_ONLY` and validates the configured official-source allowlist.
- GitHub is code hosting/CI only, not an Adobe factual-data source.
- Inventory snapshot date and product-catalog snapshot date differ; both remain historical snapshots pending a same-window refresh. The official Adobe global and business catalog pages were reachable during the 2026-12-18 audit, but the full datasets have not yet been re-ingested.
- Per-record provenance is incomplete; the inventory is a historical snapshot, not a verified current complete Adobe catalog.

## Runtime and validation status
- Live Adobe connections verified: 0.
- Product-specific entitlements, scopes and production API integrations remain unverified.
- Static source inspection completed for the manager, catalog, domain runtime, source registry, Python/PHP tests and mirrored CI runners.
- Last historically confirmed successful GitHub Actions run `50275128444` on main commit `0101435fbf45aead1d3bba6e61555a640949aa53` completed successfully: Adobe Ecosystem Python regression tests, Adobe Ecosystem PHP syntax/contracts, and root-to-backend CI parity all passed. Earlier detailed logs recorded 23 Python tests passed and five PHP suites with zero failures.
- Backend and root CI runners exist at their mirrored global ecosystem paths.
- The master workflow runner commands use those actual paths. Its path filters have now also been corrected to watch the actual nested CI directories.

## Remaining work before final approval
1. Verify lifecycle and support for the 16 versioned/legacy entries before deciding whether to retain as historical references or retire them.
2. Confirm alias-registry integration in any future product-discovery consumers; the registry is metadata-only and does not create product implementations.
3. Canonical 32-entry classification is complete (20 product/product-family/service identities and 12 shared domains); keep the catalog and reconciliation JSON in sync.
4. Rerun Python/PHP CI and root-backend parity after the provider-governance package and new tests; the current run is not yet confirmed successful.
5. Refresh `adobe_product_inventory.json` and `official_product_catalog.py` together from one dated retrieval window; preserve complete source contents.
6. Add per-record source IDs, exact URLs, retrieval timestamps and access/licensing status without fabricating missing evidence.

Repository structure and code presence are not runtime validation. A catalog mapping is not proof of endpoint, entitlement or live connectivity.

## 32-entry canonical classification — 2026-12-18
- Classified: 32/32 canonical entries.
- 20: official Adobe products, product families or product services.
- Adobe XD is an official product in maintenance mode; support for existing customers continues, but ongoing feature development has stopped.
- 12: shared platform/capability domains; not standalone commercial products.
- Adobe XD: official product in maintenance mode, based on Adobe's current Help and FAQ.
- Runtime catalog now exposes classification metadata and a regression test checks parity with the reconciliation inventory.
- This is product identity/domain classification only. Product-specific implementation, API entitlement checks, source snapshot refresh and authenticated live connectivity remain separate work.

## Alias consolidation — 2026-12-18
- Consolidated aliases: 19/19.
- New read-only resolver: `product_alias_registry.py`.
- Registry: `ADOBE_PRODUCT_ALIAS_REGISTRY.json`.
- Regression coverage: `test_adobe_product_alias_registry.py` verifies all 19 aliases and their existing canonical target directories, and keeps the Elements 2027 product distinct from the bundle alias.
- Remaining manager-only scaffolds: 71; next work is lifecycle verification for 16 versioned/legacy/lifecycle-review entries.


## Lifecycle review — 2026-12-18
- Reviewed: 16/16 versioned/legacy/lifecycle-review entries.
- 6: current product or supported version/edition references.
- 8: legacy, discontinued or support-ended references; retained as historical records.
- 1: support/maintenance transferred to Wipro (Adobe Content Server).
- 1: HTTP Dynamic Streaming lifecycle remains unconfirmed; no guessed EOL date.
- Exact per-entry findings and Adobe first-party source URLs: `ADOBE_CORE_PACKAGE_RECONCILIATION.json` → `lifecycle_audit.entries`.
- No folders deleted; all 16 still contain only generic `manager.py` and `manager.php` scaffolds. Lifecycle audit is not product implementation or API/live-connection validation.


## 71 product-aware metadata managers — 2026-12-18
- Replaced the identical generic Python and PHP managers in all 71 unmapped product folders with product-aware managers that resolve their own folder's exact record from the reconciliation inventory.
- Each manager exposes the Adobe first-party matched name, parent/family, relationship, classification, recommended action and available lifecycle evidence.
- Python contract: `get_manager().get_metadata()` and `get_manager().get_readiness()`; PHP contract: returned manager exposes `getMetadata()` and `getReadiness()`.
- Added `tests/test_unmapped_product_managers.py` to exercise all 71 Python managers and verify all 71 PHP entry files.
- Scope is discovery-only: `METADATA_ADAPTER_ONLY` / `DISCOVERY_ONLY`; API status remains `NOT_ASSESSED`, live connections verified remain 0, and integration readiness remains false. No fake endpoints, credentials, or API calls were added.


## HTTP Dynamic Streaming evidence review — 2026-12-18
- Adobe's Primetime glossary explicitly defines HTTP Dynamic Streaming (HDS) and distinguishes it from Apple's HTTP Live Streaming (HLS).
- Adobe's Dynamic Media Classic video guidance, updated 27 August 2026, still lists HDS as a desktop delivery format for MP4/H.264 assets.
- These are technical documentation references, not a current product-support policy, supported-version statement, sales listing or EOL notice.
- Lifecycle remains `LIFECYCLE_UNCONFIRMED`; no EOL date is asserted. The folder remains a historical/documented technology reference.
- The 71-folder metadata manager now exposes this additional evidence through the HDS record in the reconciliation JSON.
