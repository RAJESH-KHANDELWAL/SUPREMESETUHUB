# Adobe Catalog and Core Package Audit

## Separate official catalog snapshots — 2026-12-18

Two independent machine-readable catalog snapshots have been added on branch `audit/adobe-separated-catalogs-20261218`:

- `adobe_global_product_catalog.json` — Adobe India global catalog, source page currently reports 99 results; 99 visible names recorded.
- `adobe_for_business_product_catalog.json` — Adobe for Business catalog, source page reports 43 results; 43 visible names recorded.

Both files include their own source URL, retrieval date, result counter, listed-name count, and per-entry source URL, catalog position, record type, lifecycle status (left unconfirmed) and API status (not assessed). The Business catalog's Semrush card is retained as a partner listing and explicitly marked as not Adobe-owned.

The previous draft's 100-item global count was stale: the live Adobe India catalog read on 2026-12-18 currently reports 99 results. The corrected global snapshot removes the unsupported `Capture` entry and aligns the three ColdFusion labels to Adobe's visible card names. The older `adobe_product_inventory.json` (generated 2026-11-16) remains a historical merged snapshot and must not be treated as the current canonical source. The older `official_product_catalog.py` is also a prior global-catalog transcription. Consumers should migrate to the two separate JSON snapshots; any compatibility migration must preserve the distinction between catalog cards, bundles, product families, versioned/legacy entries and partner listings.

Validation performed on the new branch:
- Added a Python regression test in `test_adobe_core_ecosystem.py` for snapshot separation, counts, unique names, and Semrush partner classification.
- Global snapshot: 99 listed names; 99 unique names; displayed counter 99 (current page read 2026-12-18).
- Business snapshot: 43 listed names; 43 unique names; displayed counter 43.
- Semrush: one partner listing; excluded from Adobe-owned product classification.

Important limitation: Adobe's result counter is a page-level result count, not proof of 99/43 unique commercial SKUs, active support, entitlement, API availability or product lifecycle. No lifecycle or API status has been inferred.


## Source snapshot
The checked-in inventory combines entries from:
- [Adobe global product catalog](https://www.adobe.com/products/catalog.html)
- [Adobe for Business product catalog](https://business.adobe.com/products)

The snapshots are not synchronized: `adobe_product_inventory.json` declares `generated_at: 2026-11-16`, while `official_product_catalog.py` declares `CATALOGUE_SNAPSHOT_DATE = "2026-11-30"`. The official Adobe global and business catalog pages were reachable during the 2026-12-18 audit; this confirms source availability, not that the checked-in snapshots have been refreshed. The inventory URL has been corrected to the canonical `https://business.adobe.com/products` endpoint, but the two datasets still require a same-window refresh. The 119-entry merged inventory is a historical snapshot, not a verified current catalogue.

## Authority and provenance
- `adobe_official_data_sources.json` declares `ADOBE_FIRST_PARTY_ONLY`.
- GitHub repositories/mirrors and third-party catalogs are not factual sources for Adobe-owned products; GitHub is code hosting/CI only.
- The Semrush listing is marked `partner_listing_not_adobe_product` and must remain outside the Adobe-owned product set.
- Inventory entries do not yet carry complete per-record provenance (source ID, exact source URL, retrieval timestamp and access/licensing assessment).
- Product catalog visibility or API reference metadata does not prove current sales availability, entitlement, authorization or live API connectivity.

## Canonical Core catalog
- `catalog.py` registers 32 Adobe-related product-family/capability-domain entries.
- `domain_catalog.py` adds one provider-governance domain, giving 33 logical domains.
- All 32 catalog-mapped package directories exist.
- The catalog contains both named product families and shared capability areas; it is not yet a verified list of 32 separately marketed Adobe products.

## Package directory reconciliation — 2026-12-18
A main-branch listing after alias consolidation returned 106 direct-child directories:
- 2 support directories: `php/` and `tests/`.
- 1 provider-governance package: `adobe_provider_governance_core_ecosystem/` (README.md, __init__.py, manager.py), matching Google's provider-governance package surface.
- 103 product-named directories.
- 32 catalog-mapped package directories.
- 71 remaining unmapped manager-only scaffolds.

All 90 originally unmapped directories were individually classified against Adobe first-party global/business catalog evidence and the checked-in Adobe catalog snapshot. Nineteen alias/subproduct/capability folders have now been consolidated into canonical parent packages; the 71 remaining scaffolds classify as 49 product/product-line entries, 4 subproducts/editions, 1 capability, 1 bundle and 16 versioned/legacy/lifecycle-review entries. The removed 19 folders each contained only the same two generic manager files (`manager.py` and `manager.php`) with identical blobs. Their identity, source evidence and canonical targets are preserved in `ADOBE_PRODUCT_ALIAS_REGISTRY.json`; `product_alias_registry.py` provides a read-only resolver. The current Photoshop Elements 2027 product remains distinct; only its combined Elements bundle is recorded as a two-target alias. The 16 lifecycle-review entries are the next audit stage.

## CI and test evidence
- Python tests present: `test_adobe_core_ecosystem.py`, `test_official_adobe_catalogs.py`, and `tests/test_official_source_registry.py`.
- PHP contract test present: `test_adobe_core_ecosystem.php`.
- Backend and root mirrored CI runners exist under the nested global CI paths.
- The workflow runner commands already used the nested paths; its path filters still referenced obsolete shallower paths. Those path filters have now been corrected.
- Last historically confirmed successful GitHub Actions run `50275128444` on main commit `0101435fbf45aead1d3bba6e61555a640949aa53` completed successfully. Python regression tests, PHP syntax/contracts and root-to-backend parity all passed. Earlier detailed logs recorded 23 Python tests passed and five PHP suites with zero failures.

## Required closure work
1. Verify lifecycle/support for 16 versioned, legacy or lifecycle-review entries before retirement decisions.
2. Confirm future product-discovery consumers use the alias registry; registry resolution is metadata-only and does not assert implementation or entitlement.
3. The 32-entry classification is complete: 20 official product/product-family/service identities (including XD in maintenance mode) and 12 shared platform/capability domains.
4. Rerun Python/PHP CI and root-to-backend parity after the provider-governance package and added regression tests; current validation is pending.
5. Re-crawl the Adobe global and business catalogs and update both snapshots atomically from the same retrieval window.
6. Add complete per-record provenance; never invent timestamps, lifecycle states, entitlements or API support.

## Canonical 32-entry classification
All 32 entries in the canonical Adobe Core catalog have now been classified against Adobe first-party product listings and official documentation.

| Classification group | Count | Treatment |
|---|---:|---|
| Official products, product families and services | 20 | Retain as product identity/family registrations |
| Product in maintenance mode | 1 (included in the 20) | Retain product identity; do not imply active feature development |
| Shared platform or capability domains | 12 | Retain as internal cross-product domains; not standalone commercial products |

Adobe XD is officially documented by Adobe as being in maintenance mode; existing-customer support continues, but new feature development is not ongoing. This classification does not prove API availability, entitlements, runtime implementation or live connectivity. Evidence URLs and the individual decision for each entry are stored in `ADOBE_CORE_PACKAGE_RECONCILIATION.json`.

## Alias consolidation result — 2026-12-18
- 19/19 generic alias directories consolidated and removed from the standalone package tree.
- 38 generic files removed (19 `manager.py` + 19 `manager.php`); all were identical scaffolds with no unique product code.
- 19 alias records retained in the machine-readable registry and reconciliation report.
- 16 lifecycle/versioned/legacy entries remain for the next stage.


## Lifecycle audit — 2026-12-18
All 16 versioned/legacy/lifecycle-review entries have now been checked against Adobe first-party product pages, legal product descriptions, support-period matrix and Help/Experience League documentation. The results and exact source URLs are recorded per entry in `ADOBE_CORE_PACKAGE_RECONCILIATION.json`.

| Outcome | Count | Treatment |
|---|---:|---|
| Current product or supported version/edition | 6 | Retain as current product or versioned family references |
| Legacy, discontinued or support-ended | 8 | Retain as historical references; do not present as current supported products |
| Support transferred outside Adobe | 1 | Retain with Wipro identified as support/maintenance owner |
| Lifecycle not conclusively verified | 1 | Retain with explicit UNCONFIRMED status; no guessed EOL date |

Key corrections: Audience Manager and Marketo Measure have current Adobe first-party product evidence; Experience Manager Screens is available as a Cloud Service; ColdFusion 2023 support extends to 2028/2029; Acrobat Pro 2024 is a three-year term license; ColdFusion Builder, Presenter Video Express and Media Server 5 editions are historical/ended; Adobe Content Server support moved to Wipro in July 2025. Captivate Classic and FrameMaker Publishing Server are version-specific, not blanket product-wide EOL cases. HTTP Dynamic Streaming remains unresolved and is not falsely marked discontinued.

**No additional directories were deleted.** The 16 folders contain only generic manager scaffolds, not product implementations. Lifecycle classification does not create implementations, API entitlements or live connections.


## Product-aware implementation of the 71 remaining folders — 2026-12-18
- All 71 previously generic product folders now resolve product-specific identity, classification, provenance and available lifecycle evidence through their own Python and PHP manager entry points.
- Managers read the exact folder record from `ADOBE_CORE_PACKAGE_RECONCILIATION.json`; the shared manager code is identical by design, while the resolved product record is unique per folder.
- This closes the generic-scaffold gap for product discovery, not the provider integration gap: API contracts, product entitlements, OAuth scopes, credentials and live Adobe connectivity remain unverified and unimplemented.
- Regression coverage: `tests/test_unmapped_product_managers.py` iterates over all 71 entries.


## HTTP Dynamic Streaming lifecycle evidence — 2026-12-18
Adobe first-party documentation still references HDS: the Primetime glossary defines HTTP Dynamic Streaming and distinguishes it from HLS; Dynamic Media Classic video guidance updated 27 August 2026 lists HDS for desktop delivery of MP4/H.264 assets. These references do not establish current standalone product support, entitlement or an EOL date. The HDS record therefore remains `LIFECYCLE_UNCONFIRMED`; no retirement date is inferred.
