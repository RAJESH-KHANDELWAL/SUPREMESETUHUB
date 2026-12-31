# Google Core — Official Product Package Scaffold

## Source and destination

The official Google Products Directory snapshot contains 109 deduplicated display names. Each has an independent direct-child Core package under:

`backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/google_<product_slug>_core_ecosystem/`

The authoritative source mapping is:

`backend/global_ecosystem/google_ecosystem/google_official_data/google_products_folder_index.json`

## Generation

Run `python backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/scaffold_google_official_products.py --check` to validate unique folder names.
The generator preserves existing managers and uses existing ecosystem manifests or catalogue scopes when present.
It creates missing README and manager files in the resolved directory.
The [naming standard](../GOOGLE_CORE_NAMING_STANDARD.md) records the aliases.

The 109 display names match the [Google directory](https://about.google/products/) as of 31 December 2026.
Each product still requires separate evidence for any claimed API, plan or live capability.
