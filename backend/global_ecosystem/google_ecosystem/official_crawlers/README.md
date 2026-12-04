# Google official source crawl tooling

This directory contains source refresh and structural audit tooling. It is shared provider tooling, not a product package.

## Refresh selected official source families

Run from repository root:

```bash
python backend/global_ecosystem/google_ecosystem/official_crawlers/google_official_source_crawler.py --source all

# Refresh only the Google Maps Platform API/SDK directory
python backend/global_ecosystem/google_ecosystem/official_crawlers/google_official_source_crawler.py --source maps-platform

# Refresh only the Google Workspace developer products directory
python backend/global_ecosystem/google_ecosystem/official_crawlers/google_official_source_crawler.py --source workspace-products

# Refresh Google for Developers products and Develop directories
python backend/global_ecosystem/google_ecosystem/official_crawlers/google_official_source_crawler.py --source developer-products
python backend/global_ecosystem/google_ecosystem/official_crawlers/google_official_source_crawler.py --source developer-develop

# Refresh Firebase Build and Run product directories
python backend/global_ecosystem/google_ecosystem/official_crawlers/google_official_source_crawler.py --source firebase-build
python backend/global_ecosystem/google_ecosystem/official_crawlers/google_official_source_crawler.py --source firebase-run

# Refresh Google Play services package namespace reference
python backend/global_ecosystem/google_ecosystem/official_crawlers/google_official_source_crawler.py --source android-package-index
```

The crawler writes dated-at-run snapshots to `google_official_data/source_refresh/` (API Discovery JSON, Cloud docs links, About Google product links, Google Maps Platform API/SDK directory links and Google Workspace developer directory links, Google for Developers product links and Develop directory links, Firebase Build and Run directory links, and Google Play services package namespace references). It uses only Python standard library modules. It does not claim that all extracted links are products, does not infer ownership/lifecycle, and does not generate offering folders.

## Audit snapshots and existing package layout

```bash
python backend/global_ecosystem/google_ecosystem/official_crawlers/google_official_inventory_audit.py \
  --snapshot backend/global_ecosystem/google_ecosystem/google_official_data/google_products_directory_snapshot_2026_12_04.json \
  --snapshot backend/global_ecosystem/google_ecosystem/google_official_data/google_cloud_documentation_product_list_2026_12_04.json
```

The audit reports missing required package files and nested directories. It is intentionally read-only.

## Tests

```bash
python -m unittest discover -s backend/global_ecosystem/google_ecosystem/official_crawlers -v
```

## Safety and completeness

- Inspect generated snapshots and diffs before committing them.
- API Discovery entries are API-version records, not product counts.
- Google Play services Package Index entries are Java package namespaces, not independent products or installable SDK dependencies.
- HTML link lists can include navigation, community, policy and partner links.
- The parser is a discovery aid; source-specific verification remains mandatory.
- Never announce 100% completion until all source families have snapshots, entity classification, ownership and lifecycle review, layer mapping, package generation and passing audits.
