# Google Core — Official Product Package Scaffold

## Intended layout

The Google official products directory snapshot contains 109 deduplicated display names. The Core package generator creates one independent folder per name under:

`backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/google_official_products/`

Each generated product folder contains exactly these four files:

- `README.md`
- `product_manifest.json`
- `manager.py`
- `manager.php`

## Generate all packages

Run from the repository root:

```bash
python backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/scaffold_google_official_products.py --check
python backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/scaffold_google_official_products.py
```

The source of truth is:

`backend/global_ecosystem/google_ecosystem/google_official_data/google_products_folder_index.json`

## Core design boundary

Each product manager reads its local manifest and returns metadata/readiness status. It does not perform OAuth, call Google APIs, write databases, provision Cloud resources or claim live connectivity. Those operations belong in their respective layers and require separately verified official documentation and runtime credentials.

## Current implementation state

- The scaffold script is committed to the PR branch.
- The 109 product-specific Core directories are generated when the script is run from a repository checkout; they are **not yet individually committed by this scaffold-script commit**.
- Product membership comes from the dated Google directory snapshot and is not a claim of exhaustive Google lifetime inventory.
- Detailed product-specific official research remains pending verification.
