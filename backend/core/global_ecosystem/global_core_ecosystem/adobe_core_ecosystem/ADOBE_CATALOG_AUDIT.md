# Adobe Catalog and Core Package Audit

## Source snapshot
The inventory currently combines entries from:
- [Adobe global product catalog](https://www.adobe.com/products/catalog.html)
- [Adobe for Business product catalog](https://business.adobe.com/products)

The checked-in snapshots are not synchronized: `adobe_product_inventory.json` declares `generated_at: 2026-11-16`, while `official_product_catalog.py` declares `CATALOGUE_SNAPSHOT_DATE = 2026-11-30`. The inventory also retains the older `https://business.adobe.com/products.html` URL. The 119-entry merged inventory is therefore a historical snapshot, not a verified current catalogue.

## Authority and provenance
- `adobe_official_data_sources.json` declares `ADOBE_FIRST_PARTY_ONLY`.
- GitHub repositories/mirrors and third-party catalogs are not factual sources for Adobe-owned products; GitHub is code hosting/CI only.
- The Semrush listing is marked `partner_listing_not_adobe_product` and must remain outside the Adobe-owned product set.
- Inventory entries do not yet carry complete per-record provenance (source ID, exact source URL, retrieval timestamp and access/licensing assessment).
- Product catalog visibility or API reference metadata does not prove current sales availability, entitlement, authorization or live API connectivity.

## Canonical Core catalog
- `catalog.py` registers 32 canonical product families.
- `domain_catalog.py` adds one provider-governance domain, giving 33 logical domains.
- All 32 catalog-mapped product-family package directories exist.

## Direct-child package directory reconciliation — 2026-12-18
A main-branch directory listing returned 124 direct-child directories under the Adobe Core root:
- 2 support directories: `php/` and `tests/`.
- 122 product-named directories.
- 32 product-named directories map to the canonical `catalog.py` families.
- 90 additional product-named directories are not mapped by the canonical catalog.

The 90 additional directories have not yet been reconciled as official standalone Adobe products, editions/subproducts, technical/shared domains, duplicates or obsolete scaffolds. Their presence is not proof of official product identity or implementation. Do not delete or merge them until a source-backed classification and import/dependency review is complete.

## CI and test evidence
- Python tests present: `test_adobe_core_ecosystem.py`, `test_official_adobe_catalogs.py`, and `tests/test_official_source_registry.py`.
- PHP contract test present: `test_adobe_core_ecosystem.php`.
- The README and implementation status previously referenced a non-existent `test_adobe_core_domains.py`; the actual root Python test is `test_adobe_core_ecosystem.py`.
- Backend and root mirrored Adobe CI runners exist under `continuous_integration/global_ecosystem/global_continuous_integration_ecosystem/ci_adobe_ecosystem/ci_adobe_ecosystem/` and its `backend/` counterpart.
- The master workflow previously pointed to incorrect shallower paths. Those references have now been corrected in `.github/workflows/adobe-ecosystem-master.yml`.
- Test files were statically inspected but not executed in this audit. No test pass is claimed.

## Required closure work
1. Classify all 90 additional product-named directories using Adobe first-party evidence and canonical ownership decisions.
2. Run the corrected Adobe Python/PHP CI workflow and verify the result.
3. Re-crawl the current Adobe global and business catalogs and update the two snapshot files atomically from the same retrieval window.
4. Add complete per-record provenance; never invent timestamps, lifecycle states, entitlements or API support.
5. Reconcile documentation and tests after the canonical product and package map is approved.
