# Adobe Catalog and Core Package Audit

**Audit date:** 2026-12-18  
**Branch:** `main` at merge commit `cd5947332b72478c3d03b3e0ef78bc4ca8d4a242` (PR #963 merged 2026-12-18); see current reconciliation JSON for exact record-level evidence.

## Official Adobe catalog snapshots
Two separate first-party snapshots are maintained:
- `adobe_global_product_catalog.json`: Adobe global catalog page showed 99 visible results on 2026-12-18.
- `adobe_for_business_product_catalog.json`: Adobe for Business page showed 43 visible results on 2026-12-18.

The Business snapshot retains the Semrush card as a partner listing, not an Adobe-owned product. Page counters are not proof of unique commercial SKUs, current lifecycle, entitlement or API availability. The older `adobe_product_inventory.json` (generated 2026-11-16) remains a historical snapshot. `official_product_catalog.py` now reads the canonical `adobe_global_product_catalog.json` directly, eliminating the duplicate 2026-11-30 transcription and its count drift. The dated JSON snapshots still require a future same-window refresh when Adobe's live page changes.

## Authority and provenance
- `adobe_official_data_sources.json` declares `ADOBE_FIRST_PARTY_ONLY`.
- GitHub is code hosting and CI only, not a factual authority for Adobe products.
- The Semrush listing remains outside the Adobe-owned product set.
- Complete per-record source IDs, exact URLs, retrieval timestamps and access/licensing assessments are not yet available for every historical inventory record.
- Product catalog visibility or API reference metadata does not prove sales availability, entitlement, authorization or live API connectivity.

## Canonical Core catalog
- `catalog.py` registers 32 Adobe-related product-family, product/service and shared capability/platform entries.
- `domain_catalog.py` adds provider governance, giving 33 logical domains.
- All 32 canonical package directories and manifests are present.
- Classification: 20 official product/product-family/service identities (including XD in maintenance mode) and 12 shared capability/platform domains. These are not 32 separate commercial SKUs.

## Package-directory reconciliation
The Core package contains 106 direct-child directories:
- 103 product-named directories.
- `php/` and singular `test/` support directories.
- `adobe_provider_governance_core_ecosystem/` provider-governance package.

The reconciliation inventory records 71 product-named metadata-only adapters outside the canonical catalog. These have product-aware Python/PHP metadata managers, but are not complete product implementations or live integrations. Nineteen former alias/subproduct/capability folders were consolidated; their identity, evidence and canonical targets remain in `ADOBE_PRODUCT_ALIAS_REGISTRY.json`.

## Lifecycle review
All 16 versioned/legacy/lifecycle-review entries have been reviewed against Adobe first-party pages and documentation. Results are recorded in `ADOBE_CORE_PACKAGE_RECONCILIATION.json` → `lifecycle_audit.entries`.

| Outcome | Count | Treatment |
|---|---:|---|
| Current product or supported version/edition | 6 | Retain as current/versioned references |
| Legacy, discontinued or support-ended | 8 | Retain as historical references |
| Support transferred outside Adobe | 1 | Retain with Wipro as maintenance owner |
| Lifecycle unconfirmed | 1 | Retain as unconfirmed; do not invent an EOL date |

HTTP Dynamic Streaming remains `LIFECYCLE_UNCONFIRMED`. Adobe technical documentation references HDS, but those references do not establish a current standalone product-support policy or an EOL date.

## Test and CI evidence
- Root Core tests: `test_adobe_core_ecosystem.py`, `test_official_adobe_catalogs.py`, and `test_adobe_product_alias_registry.py`.
- Additional internal tests are in singular `test/`, including official-source registry and 71-manager regression coverage.
- Central Python/PHP launchers are in `backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/`.
- Root/backend CI runners are mirrored under the global CI paths.
- Baseline main CI: run **50332783349** (run number **127**) on commit `2ac0f697971d94d1325d27475165d523c2842f8d` passed all three jobs.
- PR #963 validation: Adobe Ecosystem Master CI run **50334356472** (run number **128**) on head `b6ee7fcabf7f61b36eebd7556047d0c4db3eb4e4` passed Python regression, PHP syntax/contracts and root-to-backend parity before merge. That exact PR head was merged to `main` as `cd5947332b72478c3d03b3e0ef78bc4ca8d4a242`.
- Six mirrored Adobe Core workflow files have identical blob SHA `09fa2e00b16fce20fe317abdb3a0adb4d7728441`.

## Remaining closure work
1. Refresh the global and Business catalog snapshots atomically from one retrieval window.
2. Complete per-record provenance and licensing/access assessment.
3. Keep HDS lifecycle unconfirmed unless authoritative Adobe evidence resolves it.
4. Build and test actual Adobe provider API integrations in the dedicated API layer; Core metadata alone is not integration.
5. Do not describe the 71 metadata adapters as completed product implementations.

**Conclusion:** The catalog classification, alias consolidation, lifecycle review, metadata-adapter contracts and latest recorded CI are validated. This is not a claim of full production readiness or live Adobe connectivity.
