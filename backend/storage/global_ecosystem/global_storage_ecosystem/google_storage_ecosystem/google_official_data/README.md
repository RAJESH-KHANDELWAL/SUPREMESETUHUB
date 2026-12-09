# Google Official Data — STORAGE

This directory is the STORAGE view of Google's official-source inventory.

## Scope
Google official storage, object/file/block storage and data-retention references where source evidence supports storage capability. Do not classify every Google service as storage.

## Canonical source of truth
`backend/global_ecosystem/google_ecosystem/official_source_registry.json`

This directory references the canonical registry; it does not create a competing Google-wide product list.

## Rules
- Keep Google's published product/API identity separate from this repository's STORAGE classification.
- Do not invent products, APIs, versions, official categories or counts.
- API Discovery records are API/version records, not product counts.
- Do not sum overlapping Google catalogs or claim a Google-wide grand total.
- Map records here only when official Google documentation supports the capability.
- Live source synchronization remains centralized in `backend/global_ecosystem/google_ecosystem/official_source_sync.py`.

## Files
- `catalog_scope.json`: scope and classification policy.
- `manager.py` / `manager.php`: read-only view of the canonical registry filtered to the six source IDs explicitly listed in `catalog_scope.json`.
- The six-source count is this repository's curated STORAGE source view, not Google's total product count or the size of the global registry.
- `test_manager.py`: registry and count-policy tests.
