# Adobe Catalog Audit

## Source snapshot

Reviewed on 2026-11-16:
- [Adobe global product catalog](https://www.adobe.com/products/catalog.html): page reports 100 results and Adobe states it offers nearly 100 products.
- [Adobe for Business product catalog](https://business.adobe.com/products.html): page reports 43 results.

The machine-readable `adobe_product_inventory.json` merges named entries visible in both pages and de-duplicates names. It marks versioned, legacy, uncertain-lifecycle and partner entries separately. Catalog counts are source-page result counts, not counts of unique standalone software products; bundles, editions, services, platforms and capabilities can all appear as catalog entries.

## What this audit does and does not establish

- Establishes a broad named inventory from the two official Adobe catalog pages.
- Does not assert that every listing is independently purchasable or has a public API.
- Does not infer lifecycle state from a product name alone.
- Does not include every capability, plan, SKU, beta, retired product, acquired brand, regional variation or undocumented internal service.
- Requires periodic re-crawl and per-product lifecycle/API verification to maintain completeness.

## Core package coverage

All 32 canonical Core domains have a package scaffold with the ten standard directories. A scaffold is not a production implementation and does not imply live Adobe connectivity.

## Follow-up review — 2026-12-14

The current first-party source review identified provenance drift that must be resolved before this inventory is treated as a current catalogue snapshot:

- The current Adobe for Business catalogue is published at `https://business.adobe.com/products`; the inventory still records the older `https://business.adobe.com/products.html` URL.
- `adobe_product_inventory.json` declares `generated_at: 2026-11-16`, while `official_product_catalog.py` declares `CATALOGUE_SNAPSHOT_DATE = 2026-11-30`. These are different snapshots and must not be presented as one synchronized crawl.
- The current Adobe for Business page reports 43 results. This is a page result count, not a count of unique Adobe products.
- Inventory entries currently carry a top-level source list and catalogue status, but not complete per-record provenance (source ID, exact source URL, retrieval timestamp, and access/licensing assessment). A fresh ingestion should add those fields per record; do not fabricate missing timestamps or infer entitlements.
- The Semrush entry is already marked `partner_listing_not_adobe_product`; it must remain outside the Adobe-owned product set.
- Adobe Developer Console documentation states that API availability is organization/license/permission dependent. A product catalogue listing or API reference listing is not proof of entitlement or a live API connection.

Until a source-by-source recrawl and per-record provenance pass is completed, treat the existing 119-entry inventory as a historical merged snapshot requiring refresh, not as a verified current product catalogue.
