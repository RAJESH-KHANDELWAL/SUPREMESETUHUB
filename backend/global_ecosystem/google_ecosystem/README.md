# GOOGLE ECOSYSTEM

Canonical global hierarchy: `backend/global_ecosystem/google_ecosystem/`

This is the top-level Google ecosystem package in SUPREMESETUHUB. It maintains the provider-level product namespace index, official source registry, source-scoped snapshots, inventory manager, technical-layer mapping policy and audit roadmap.

## Package contract

- `catalog_scope.json` — machine-readable scope, boundaries, source policy, counts and verification status.
- `manager.py` — Python metadata manager and explicit source-sync entrypoint.
- `manager.php` — PHP read-only status manager.
- `test_manager.py` — root manager contract tests.
- `official_source_registry.json` — Google-owned public source registry.
- `official_catalog_manifest.json` — source-specific count semantics and current snapshot notes.
- `official_source_sync.py` — explicit, opt-in snapshot synchronizer.
- `official_inventory.py` — source inventory reader.
- `test_official_inventory.py`, `test_official_source_sync.py` — inventory and synchronizer tests.

## Seven repository-defined technical layers

CORE, API, ENGINE, SERVER, STORAGE, DATABASE and CLOUD are repository-defined mapping layers, not a taxonomy published by Google. Each product receives only the layers supported by official evidence. Do not create folders merely to inflate counts.

## Official source policy

Google-owned primary sources are registered in `official_source_registry.json`. Each source is refreshed and counted independently. Consumer product directories, Google Cloud documentation references, commercial catalog headlines and API/version discovery records are different datasets. Never add their counts into one global Google product total.

The current Google About snapshot and Google Cloud reference snapshot are historical repository snapshots and require refresh before being treated as current. See `GOOGLE_ECOSYSTEM_MASTER_BLUEPRINT.md` and `GOOGLE_ECOSYSTEM_AUDIT_PLAN.md`.

## Explicit source refresh

From repository root:

```bash
python -m backend.global_ecosystem.google_ecosystem.official_source_sync
```

Importing the module does not fetch remote sources. The sync command runs only when explicitly invoked.

## Verification boundary

The managers report repository metadata. They do not imply an authenticated Google account, live API access, deployed resources, billing configuration or infrastructure deployment. Use `OFFICIAL_VERIFIED`, `OFFICIAL_CANDIDATE`, `REPOSITORY_DEFINED` and `PENDING_VERIFICATION` precisely.
