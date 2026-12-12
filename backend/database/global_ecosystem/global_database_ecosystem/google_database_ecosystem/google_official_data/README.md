# Google Official Data — DATABASE

This directory is the DATABASE view of Google's official-source inventory.

## Scope
Google official database and data-platform references, including product documentation where source evidence supports database capability. Do not classify every Google service as a database.

## Canonical source of truth
`backend/global_ecosystem/google_ecosystem/official_source_registry.json`

This directory references the canonical registry; it does not create a competing Google-wide product list.

## Rules
- Keep Google's published product/API identity separate from this repository's DATABASE classification.
- Do not invent products, APIs, versions, official categories or counts.
- API Discovery records are API/version records, not product counts.
- Do not sum overlapping Google catalogs or claim a Google-wide grand total.
- Map records here only when official Google documentation supports the capability.
- Live source synchronization remains centralized in `backend/global_ecosystem/google_ecosystem/official_source_sync.py`.

## Files
- `catalog_scope.json`: scope and classification policy.
- `manager.py` / `manager.php`: read-only view of canonical source registry.
- `test_manager.py`: registry and count-policy tests.
