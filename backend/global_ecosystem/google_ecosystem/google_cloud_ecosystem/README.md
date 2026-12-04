# GOOGLE CLOUD ECOSYSTEM — CROSS-LAYER INDEX

This directory is the Google-wide ecosystem index for Google Cloud. The canonical provider catalogue and CLOUD implementation boundary live at:

`backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/`

Related technical views:

- ENGINE: `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/google_cloud_engine_ecosystem/`
- SERVER: `backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/google_cloud_server_ecosystem/`
- CLOUD: `backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/`

Official Google Cloud product reference: https://docs.cloud.google.com/docs/product-list  
Commercial product directory: https://cloud.google.com/products

## Evidence and inventory files

- `official_sources.json` — official source register and counting policy.
- `layer_inventory.json` — dated 188-entry / 14-category documentation snapshot reference and links to canonical technical views.
- `catalog_scope.json` — cross-layer routing and source metadata.
- `manager.py` / `manager.php` — read-only cross-layer status.
- `test.py` — root-level smoke tests for cross-layer paths and inventory metadata.
- `test_manager.py` — existing index contract tests.

## Count semantics

The 188 entries and 14 categories belong to the dated Google Cloud documentation quick-reference snapshot. Google's commercial directory separately advertises 150+ products; that rounded headline is not an exact itemized count. Do not add the two figures together or treat every documentation entry as a separately billed product.

The ENGINE and SERVER folders are repository-defined technical views, not Google's own architecture taxonomy. Product-layer mappings require product-specific official evidence. No live project connection or cloud resource provisioning is claimed.
