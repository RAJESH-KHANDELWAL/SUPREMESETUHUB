# Adobe Core Implementation Status

**Audit date:** 2026-12-18  
**Branch inspected:** `main` at merge commit `cd5947332b72478c3d03b3e0ef78bc4ca8d4a242` (PR #963 merged 2026-12-18).

## Canonical implementation
- Canonical catalog: 32 Adobe-related product-family, product/service and shared capability/platform entries.
- Logical domain inventory: 33 (32 catalog entries plus provider governance).
- Python entry point: `manager.py` / `get_manager()`.
- PHP interoperability facade: `manager.php` with `php/AdobeCoreContract.php`.
- Shared control plane: catalog, contracts, domain runtime, module service, orchestrator, policy and service.
- Canonical package manifests: 32/32 present and checked by regression tests.
- Product classification: 20 official Adobe product/product-family/service identities (including XD in maintenance mode) and 12 shared capability/platform domains.

## Package reconciliation
- Direct-child directories: 106 = 103 product-named directories + `php/` + `test/` + provider-governance package.
- 19 alias/subproduct/capability directories were consolidated; their identities, evidence and canonical targets remain in `ADOBE_PRODUCT_ALIAS_REGISTRY.json`.
- 71 remaining product-named directories have product-aware metadata adapters. These expose identity, classification, provenance and readiness metadata; they are not full product implementations.
- Lifecycle review: 16/16 entries reviewed — 6 current/supported-version references, 8 legacy/ended references, 1 external-maintenance reference (Adobe Content Server/Wipro), and 1 unconfirmed lifecycle (HTTP Dynamic Streaming).
- The HDS folder remains a documented technology reference. Adobe technical documentation is not enough to assert current product support or an EOL date.
- Exact counts and per-entry evidence are in `ADOBE_CORE_PACKAGE_RECONCILIATION.json`.

## Test layout and CI
- Internal Core tests use the singular `test/` directory.
- Root-level Core regression tests remain `test_adobe_core_ecosystem.py`, `test_official_adobe_catalogs.py`, and `test_adobe_product_alias_registry.py`.
- The central Python and PHP launchers are under `backend/test/global_ecosystem/global_test_ecosystem/test_adobe_ecosystem/`.
- Python CI runs the central launcher, alias-registry regression, and complete Core `test/` directory once; it does not separately rerun test modules already imported by the central launcher.
- PHP CI runs the central PHP contract launcher and the 71-manager PHP contract suite once.
- Baseline main CI: run **50332783349** (run number **127**) on commit `2ac0f697971d94d1325d27475165d523c2842f8d` passed all three jobs.
- PR #963 validation: Adobe Ecosystem Master CI run **50334356472** (run number **128**) on head `b6ee7fcabf7f61b36eebd7556047d0c4db3eb4e4` passed Python regression, PHP syntax/contracts and root-to-backend parity before merge. That exact PR head was merged to `main` as `cd5947332b72478c3d03b3e0ef78bc4ca8d4a242`.
- Six mirrored Adobe Core workflow files have identical blob SHA `09fa2e00b16fce20fe317abdb3a0adb4d7728441`.

## Data authority and runtime boundary
- The source registry enforces `ADOBE_FIRST_PARTY_ONLY`; GitHub is code hosting/CI, not an Adobe product-data authority.
- Separate snapshots are maintained for Adobe global (99 visible entries) and Adobe for Business (43 visible entries). These are page-card counts, not verified unique commercial SKU totals.
- The older merged 119-entry inventory remains a historical snapshot. The Python product-catalog view now reads the canonical global JSON snapshot directly, avoiding a duplicate transcription. The dated global and Business JSON snapshots still need future refreshes when their live source pages change; complete per-record provenance remains outstanding.
- Live Adobe API integrations verified: **0**.
- Product entitlements, OAuth scopes, credentials, production API behavior and authenticated live connectivity are not verified. Metadata registration is not proof of integration readiness.

## Remaining work before unconditional completion
1. Refresh both official catalog snapshots in one retrieval window and reconcile the historical merged inventory without fabricating missing records.
2. Complete per-record provenance (source ID, exact first-party URL, retrieval timestamp and access/licensing assessment).
3. Keep HDS lifecycle explicitly unconfirmed until Adobe first-party evidence establishes a support state.
4. Implement and validate actual Adobe API integrations only in the dedicated API layer, with documented entitlements, scopes and credentials.
5. Continue to report the 71 adapters as metadata-only until product-specific behavior is genuinely implemented and tested.

**Conclusion:** Core catalog, metadata, structural regression and CI layers are validated. The Adobe Core metadata/control-plane work is not equivalent to 100% production integration or full product implementations.
