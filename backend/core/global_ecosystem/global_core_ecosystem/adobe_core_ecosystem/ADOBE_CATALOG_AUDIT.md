# Adobe Catalog and Core Package Audit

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
A main-branch listing returned 125 direct-child directories after adding the provider-governance package:
- 2 support directories: `php/` and `tests/`.
- 1 provider-governance package: `adobe_provider_governance_core_ecosystem/` (README.md, __init__.py, manager.py), matching Google's provider-governance package surface.
- 122 product-named directories.
- 32 catalog-mapped package directories.
- 90 unmapped product-named directories.

All 90 formerly unmapped directories contain the same generic `manager.py` and `manager.php` file blobs; they are manager-only scaffolds, not independent implementations. On 2026-12-18, all 90 were individually classified against Adobe first-party global/business catalog evidence and the checked-in Adobe catalog snapshot. Results: 54 product/product-line entries, 14 subproducts/editions, 4 capabilities, 2 bundles and 16 versioned/legacy/lifecycle-review entries. Exact per-folder match, parent family, relationship, action and official source URLs are recorded in `ADOBE_CORE_PACKAGE_RECONCILIATION.json`. A separate full-tree check found seven redundant `.gitkeep` placeholders in mapped package directories; all seven have been removed. No product folder was deleted: the safe next step is to consolidate the 19 folders explicitly marked for merge, retain Technical Communication Suite as a suite reference, and resolve lifecycle for the 16 versioned/legacy/lifecycle-review entries.

## CI and test evidence
- Python tests present: `test_adobe_core_ecosystem.py`, `test_official_adobe_catalogs.py`, and `tests/test_official_source_registry.py`.
- PHP contract test present: `test_adobe_core_ecosystem.php`.
- Backend and root mirrored CI runners exist under the nested global CI paths.
- The workflow runner commands already used the nested paths; its path filters still referenced obsolete shallower paths. Those path filters have now been corrected.
- Last historically confirmed successful GitHub Actions run `50275128444` on main commit `0101435fbf45aead1d3bba6e61555a640949aa53` completed successfully. Python regression tests, PHP syntax/contracts and root-to-backend parity all passed. Earlier detailed logs recorded 23 Python tests passed and five PHP suites with zero failures.

## Required closure work
1. Consolidate the 19 explicitly marked merge candidates into canonical parent packages after migrating references and tests; retain Technical Communication Suite as a bundle reference.
2. Verify lifecycle/support for 16 versioned, legacy or lifecycle-review entries before retirement decisions.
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
