# GOOGLE ECOSYSTEM

Canonical global hierarchy: `backend/global_ecosystem/google_ecosystem/`

This directory is the evidence and product-namespace index for Google's publicly documented products, services, developer platforms, APIs and related capabilities. It does not represent Google's private internal systems or claim that every folder is a current Google product.

## Start here

- [Master architecture blueprint](GOOGLE_ECOSYSTEM_MASTER_BLUEPRINT.md)
- [Official catalog manifest](official_catalog_manifest.json)
- [Layer mapping policy](layer_mapping_policy.json)
- [Official source registry](official_source_registry.json)
- [Official inventory reader](official_inventory.py)
- [Official source synchronizer](official_source_sync.py)

## Seven repository-defined technical layers

1. CORE — product identity, domain contracts and lifecycle.
2. API — documented public interfaces, methods, schemas, auth and versions.
3. ENGINE — execution, runtimes, compute and orchestration.
4. SERVER — documented hosting, deployment, networking and service delivery.
5. STORAGE — object, block, file, backup, archive and data movement.
6. DATABASE — relational, document, key-value, warehouse and other database capabilities.
7. CLOUD — Google Cloud provider-level services, resource hierarchy and management.

These names are repository architecture classifications, not a Google-published taxonomy. A product receives only the layers supported by evidence; not every product needs all seven.

## Official sources and counting

| Source | URL | Count semantics |
|---|---|---|
| Google products directory | https://about.google/products/ | Three overlapping filters; snapshot has 76 For all, 27 For business, 19 For developers and 109 unique exact-name entries |
| Google Cloud commercial catalog | https://cloud.google.com/products | Google advertises 150+; not an exact itemized total |
| Google Cloud product reference | https://docs.cloud.google.com/docs/product-list | Current repository snapshot contains 188 documentation entries in 14 categories; not necessarily standalone commercial products |
| Google developer products | https://developers.google.com/products | Developer platforms, tools, products and programs |
| Workspace developer products | https://developers.google.com/workspace/products | Apps, APIs, Apps Script, add-ons and extensions |
| API Discovery | https://discovery.googleapis.com/discovery/v1/apis | API/version records, not product records |

**Never add these counts together.** The catalogs overlap and describe different entity types. The repository currently has 129 global product namespace folders; that is a folder count, not a verified count of active Google products.

## Product namespaces

Each `google_*_ecosystem/` folder is a repository namespace. Its existence does not prove current product status, public API availability, independent billing, or live integration. Check its README and `catalog_scope.json` for evidence and status.

## Cross-layer locations

- CORE: `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/`
- API: `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/`
- ENGINE: `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/`
- SERVER: `backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/`
- STORAGE: `backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/`
- DATABASE: `backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/`
- CLOUD provider package: `backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud/`
- CLOUD product-reference index: `backend/global_ecosystem/google_ecosystem/google_cloud_ecosystem/`

Each layer is repository-defined. Official identity and source evidence remain centralized in this canonical Google ecosystem inventory.

## Required package contract

Where a layer is applicable, its product package should contain:
- `README.md`
- `catalog_scope.json`
- `manager.py`
- `manager.php`
- `test_manager.py`

Do not create empty folders merely to inflate counts. Mark unsupported layers `NOT_APPLICABLE`; uncertain mappings `PENDING_VERIFICATION`.

## Source refresh

Run the synchronizer explicitly from the repository root:

```bash
python -m backend.global_ecosystem.google_ecosystem.official_source_sync
```

It is intended to write dated source snapshots under `official_data/`. Importing the module must not make network calls. Each source should fail independently, and the last successful snapshot must be preserved if a refresh fails.

## Status and security

- `OFFICIAL_VERIFIED`: exact entity supported by a current Google-owned source.
- `OFFICIAL_CANDIDATE`: listed by Google but entity/lifecycle needs review.
- `REPOSITORY_DEFINED`: technical grouping created for this repository.
- `PENDING_VERIFICATION`: evidence is incomplete.
- `RETIRED_VERIFIED`: official retirement evidence exists.
- `IMPLEMENTED_METADATA_ONLY`: code manages metadata only.
- `INTEGRATION_NOT_CONFIGURED`: no authenticated provider integration configured.
- `LIVE_INTEGRATION_VERIFIED`: use only after an actual authenticated integration test.

Never commit API keys, OAuth tokens, service-account JSON or private keys. Do not claim live Google resources, deployments, API calls or account connections from static catalog files.
