# Google Official Data — SERVER

This directory is the SERVER view of Google's official-source inventory.

## Scope
Google official server, hosting, runtime, networking and infrastructure references where supported by official source evidence. Do not infer a Google-branded server product from generic server architecture.

## Source of truth
The canonical registry is maintained at:
`backend/global_ecosystem/google_ecosystem/official_source_registry.json`

This directory references that registry; it does not create a competing Google-wide product list.
The official sources are Google-owned endpoints. Their original scope and count semantics must be retained.

## Rules
- Separate Google's published product/API names from this repository's SERVER classification.
- Do not invent products, APIs, versions, product counts, or official categories.
- An API Discovery record represents an API/version entry, not necessarily a distinct product.
- Do not claim a Google-wide grand total.
- Live sync is not performed by these read-only manager files.
- Product-to-domain mappings require explicit official documentation evidence.

## Files
- `catalog_scope.json`: domain boundary and classification policy.
- `manager.py` / `manager.php`: read-only view of canonical source registry.
- `test_manager.py`: scope and registry-reference tests.

The live source synchronizer remains centralized in
`backend/global_ecosystem/google_ecosystem/official_source_sync.py`.
