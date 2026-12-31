# Google ecosystem — repository-wide structure map

Audit baseline: 2026-12-04  
Branch: `google-global-backend-ecosystem-audit-2026-12-04`  
Scope: map existing Google ecosystem locations across the repository without duplicating ownership or inventing Google-private infrastructure.

## 1. Provider-wide canonical registry

- `backend/global_ecosystem/README.md` — global provider ecosystem entrypoint.
- `backend/global_ecosystem/google_ecosystem/` — Google provider catalogue, source registry, product namespaces and cross-layer mapping.
- `backend/global_ecosystem/google_ecosystem/product_ecosystem_registry.json` — provider-to-product and shared-layer registry.
- `backend/global_ecosystem/google_ecosystem/official_source_registry.json` — Google-owned public source registry.
- `backend/global_ecosystem/google_ecosystem/official_catalog_manifest.json` — source-specific snapshot/count semantics.

The provider package currently has 136 direct child directories and 24 direct files. This is a repository directory count, not Google's official product count.

## 2. Seven canonical technical packages

| Layer | Canonical implementation path | Direct child dirs | Direct files |
|---|---|---:|---:|
| API | `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/` | 158 | 14 |
| CORE | `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/` | 191 | 26 |
| DATABASE | `backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/` | 65 | 3 |
| STORAGE | `backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/` | 214 | 16 |
| ENGINE | `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/` | 81 | 24 |
| SERVER | `backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/` | 85 | 18 |
| CLOUD | `backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/` | 22 | 21 |

Counts are raw direct children on the audit baseline. They include support namespaces and are not official Google product totals.

## 3. Cross-cutting repository locations already present

These locations exist and must be audited by responsibility before adding Google-specific code:

- `backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/` — backend infrastructure integration boundary.
- `backend/connection/global_ecosystem/global_connection_ecosystem/` — connection boundary.
- `backend/foundation/global_ecosystem/global_foundation_ecosystem/` — backend foundation boundary.
- `backend/ai/global_ecosystem/global_ai_ecosystem/` — AI boundary.
- `frontend/foundation/global_ecosystem/global_foundation_ecosystem/` — frontend foundation boundary.
- `frontend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/` — frontend infrastructure boundary.
- `backend/provider/global_ecosystem/global_provider_ecosystem/` — provider abstractions and registry.
- `backend/integration/provider/` and `backend/integration/connector/` — integration/connector boundaries.
- `backend/global_hub/` and `backend/global_setu/` — global hub/Setu boundaries.
- `foundation/registry/` — repository foundation registry.
- `workflow/` — existing repository automation workflows.
- `schemas/` — shared JSON schemas.

These are not additional Google product catalogues. Google adapters, credentials, runtime clients or frontend screens must only be added where the owning package contract requires them.

## 4. Product namespace structure

The provider package currently contains product-named folders such as `google_gmail_ecosystem/`, `google_drive_ecosystem/`, `google_bigquery_ecosystem/`, `google_maps_ecosystem/`, `google_firebase_ecosystem/` and others. Their presence alone does not prove that each folder has complete implementation files or that the name is an independently sold Google product.

The seven technical packages contain their own layer-specific namespaces. Product identity must be reconciled using canonical product IDs and official evidence, not folder-name similarity alone.

## 5. Required next audit and implementation sequence

1. Enumerate every product folder in the provider package and all seven canonical technical packages.
2. Build a product-ID crosswalk; identify missing, duplicate, renamed, retired and non-product entries.
3. Verify each product against Google-owned primary sources; retain URL, retrieval timestamp, evidence note and status.
4. Classify each of the seven layers per product as `APPLICABLE`, `NOT_APPLICABLE` or `PENDING_VERIFICATION`.
5. Inspect existing files before adding files. Add layer-specific files only when that layer's documented capability applies.
6. Audit DATABASE and STORAGE especially carefully: a product folder is not proof of a database or storage service.
7. Add tests for schema validity, path parity, source provenance, duplicate IDs and layer applicability.
8. Audit cross-cutting infrastructure, connection, foundation, AI, provider and integration packages separately; do not create duplicate product catalogues there.
9. Run the relevant test suites and report actual pass/fail results before proposing a merge to `main`.

## 6. Evidence and implementation boundaries

- The seven-layer taxonomy is repository-defined; it is not an official Google taxonomy.
- Google product directories, Cloud documentation reference lists, API discovery records and commercial catalogue headlines have different counting semantics and must not be summed.
- A metadata manager is not a live Google integration.
- Never commit API keys, OAuth tokens, service-account private keys or other credentials.
- Never claim access to Google's private engines, servers or internal network topology.
- Do not mark a product-layer mapping verified without an explicit Google-owned source.

## 7. Current completion status

This map records the repository-wide locations and the next audit sequence. It does not claim that all product folders have been audited, that all files are implemented, that tests have passed, or that changes have been merged to `main`.
