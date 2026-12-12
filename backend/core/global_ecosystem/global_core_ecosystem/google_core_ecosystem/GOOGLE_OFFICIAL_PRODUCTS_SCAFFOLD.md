# Google Core — Official Product Package Scaffold

## Source and destination

The official Google Products Directory snapshot contains 109 deduplicated display names. Each has an independent direct-child Core package under:

`backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/google_<product_slug>_core_ecosystem/`

The authoritative source mapping is:

`backend/global_ecosystem/google_ecosystem/google_official_data/google_products_folder_index.json`

## Standard package files

- `README.md` — product identity, evidence, layer boundary and research checklist.
- `product_manifest.json` — canonical identity, source URL and verification status.
- `manager.py` — Python metadata manager.
- `manager.php` — PHP metadata manager.

The 42 packages added in the current expansion contain all four files. Existing 67 exact-match packages were preserved with their richer structures; file parity across those packages remains an explicit audit task.

## Generator

Run from the repository root:

```bash
python backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/scaffold_google_official_products.py --check
python backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/scaffold_google_official_products.py
```

The generator preserves existing files and creates only missing baseline files. It must not overwrite richer product-specific implementations.

## Core design boundary

Each product manager reads its local manifest and returns metadata/readiness status. It does not perform OAuth, call Google APIs, write databases, provision Cloud resources or claim live connectivity. Those operations belong in their respective layers and require separately verified official documentation and runtime credentials.

## Current implementation state

- 109/109 official directory entries have dedicated Core package folders.
- 42 new folders were added to the current PR branch with README, manifest, Python manager and PHP manager.
- 67 pre-existing exact-match package folders were preserved.
- Product membership comes from the dated Google directory snapshot and is not a claim of exhaustive Google lifetime inventory.
- Product-specific research remains pending wherever a manifest or README says so.
- PR #723 remains open; these changes are not yet in `main`.
