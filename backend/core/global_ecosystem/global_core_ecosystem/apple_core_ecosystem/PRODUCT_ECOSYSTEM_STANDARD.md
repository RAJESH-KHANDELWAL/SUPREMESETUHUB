# Apple Product Core Ecosystem Standard

Apple Core has two distinct inventories:

1. **Eight integration-focused Core registrations** in the existing product/domain catalog. These are implemented provider modules and must not be mistaken for the full Apple catalogue.
2. **187 official offering-family records across 15 categories**, each represented by a direct `apple_<offering>_core_ecosystem/` package under `apple_core_ecosystem/`. Each family package contains `manager.py` and `manager.php` and resolves metadata from the root `official_offerings_inventory.json`.

The provider-level managers expose the complete offering work map. Core owns identity, capability metadata, lifecycle, policy and readiness. Apple API transport and authentication remain in the API layer; Storage, Database, Runtime/Engine and Application/UI retain their independent responsibilities. No live integrations are claimed.
