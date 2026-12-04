# Google Official Data — Four Source Catalogues

This package stores four separate Google-owned public catalogue sources. It does **not** publish a combined Google-wide total because the sources overlap and describe different entity types.

| File | Official source | Snapshot state |
|---|---|---|
| `google_products_directory.json` | https://about.google/products/ | 109 exact-name deduplicated displayed names across overlapping filters |
| `google_cloud_commercial_catalog.json` | https://cloud.google.com/products | Google advertises 150+ products; 79 visible named entries captured here are partial, not exhaustive |
| `google_cloud_documentation_product_list.json` | https://docs.cloud.google.com/docs/product-list | 188 documentation reference entries across 14 categories in the checked-in snapshot |
| `google_api_discovery_directory.json` | https://discovery.googleapis.com/discovery/v1/apis | Official dynamic API/version directory registered; payload not captured |

## Counting rules

- Never add these four counts together.
- The Google Products filters overlap; 109 is exact displayed-name deduplication within that snapshot only.
- Google Cloud's 150+ is a rounded official headline, not an exact itemized count.
- The 188 Cloud documentation entries are quick-reference entries, not necessarily unique billable products.
- API Discovery entries represent API versions; one API may have multiple versions.
- Empty API Discovery `items` means its endpoint payload has not yet been archived; it is not a zero-API claim.
- Retain source URL, retrieval date, source scope, completeness and entity type with every snapshot.

These are official-source catalogues. The seven CORE/API/ENGINE/DATABASE/STORAGE/SERVER/CLOUD layers are repository-defined technical views, not Google's published internal architecture.

## Refreshing the API Discovery list

Run from the repository root:

```bash
python -m backend.global_ecosystem.google_ecosystem.google_official_data.refresh_google_api_discovery
```

This explicit command retrieves the official API Discovery endpoint with `preferred=false`, validates each API ID/name/version, and archives the response and retrieval timestamp in `google_api_discovery_directory.json`. Importing the script does not make a network request.
