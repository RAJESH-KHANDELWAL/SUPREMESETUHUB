# GOOGLE ECOSYSTEM

Canonical global hierarchy: `backend/global_ecosystem/google_ecosystem/`

This is the top-level Google ecosystem package in SUPREMESETUHUB. It maintains the provider-level product namespace index, official source registry, source-scoped snapshots, inventory manager, technical-layer mapping policy and audit roadmap.

## Where to start

| Location | Purpose |
|---|---|
| [Namespace classification](namespace_classification.json) | Directory membership for products, layers and governance |
| [Gmail](google_gmail_ecosystem/) and [Drive](google_drive_ecosystem/) | Product packages with managers and tests |
| [Product reference index and historical audits](documentation/) | Each product folder has a `catalog_scope.json` with an official reference and evidence boundary. |
| [Master governance](google_master_governance_ecosystem/) and [provider governance](google_provider_governance_ecosystem/) | Governance references |
| [Provider manifest](provider_manifest.json) | Seven technical layers, including Cloud |
| [Official data](google_official_data/) and [runtime](runtime/) | Source records and runtime code |

Use dated audits as historical records. Directory counts describe this project only.

Read any registered product through Python `get_manager().product_scope("google_gmail_ecosystem")` or PHP `$manager->productScope("google_gmail_ecosystem")`. Both read local records only. Unknown layer mappings still need evidence.

## Canonical provider architecture

- `GOOGLE_PROVIDER_ARCHITECTURE.md` — seven-layer ownership, canonical paths, evidence rules and security boundaries.
- `provider_manifest.json` — machine-readable provider/layer map and Google-owned source registry.

The seven repository-defined layers are CORE, API, DATABASE, STORAGE, ENGINE, SERVER and CLOUD. This is the repository's technical organization, not an architecture published by Google. Each offering maps only to the layers supported by official evidence.

## Package contract

- `catalog_scope.json` — machine-readable scope, boundaries, source policy, counts and verification status.
- `manager.py` — Python metadata manager and explicit source-sync entrypoint.
- `manager.php` — PHP read-only status manager.
- `official_source_registry.json` — Google-owned public source registry.
- `official_catalog_manifest.json` — source-specific count semantics and current snapshot notes.
- `official_source_sync.py` — explicit, opt-in snapshot synchronizer.
- `official_inventory.py` — source inventory reader.

## Canonical backend implementation paths

| Layer | Canonical implementation path |
|---|---|
| CORE | `backend/core/global_ecosystem/global_core_ecosystem/google_core_ecosystem/` |
| API | `backend/api/global_ecosystem/global_api_ecosystem/google_api_ecosystem/` |
| DATABASE | `backend/database/global_ecosystem/global_database_ecosystem/google_database_ecosystem/` |
| STORAGE | `backend/storage/global_ecosystem/global_storage_ecosystem/google_storage_ecosystem/` |
| ENGINE | `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/` |
| SERVER | `backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/` |
| CLOUD | `backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/` |

## Official source policy

Google-owned product directories, Google Cloud commercial catalogues, Cloud documentation references, developer product directories and API/version discovery records are different datasets and may overlap. Never add their counts into one global Google product total. Each imported record must preserve source URL, retrieval date, source scope and verification status.

## Verification boundary

The managers report repository metadata. They do not imply an authenticated Google account, live API access, deployed resources, billing configuration or infrastructure deployment.

## Central CI and test ownership

- [Master governance workflow](../../../.github/workflows/workflow_google_master_governance_core_ecosystem.yml)
- [Central Google tests](../../test/global_ecosystem/global_test_ecosystem/test_google_ecosystem/)

## Evidence and access checks

[Product and layer index](documentation/README.md) shows repository classifications based on Google references. Python `get_manager().layer_coverage()` and PHP `$manager->layerCoverage()` list the same documented mappings. Unknown means more evidence is needed. CORE includes historical identities. API coverage can include SDKs and does not guarantee a REST method or an enabled account.

Python callers may explicitly call `get_manager().check_access(slug, token_provider, resource=resource)` with a callable returning a short-lived access token from the host's authorized credential store. Never commit tokens. Each check makes a single metadata GET and returns only the slug, HTTP status and verification flag. No automatic probe, token refresh or grant is performed.

| Slug | Resource | Google method |
|---|---|---|
| google_gmail_ecosystem | None | [Profile](https://developers.google.com/workspace/gmail/api/reference/rest/v1/users/getProfile) |
| google_drive_ecosystem | None | [About](https://developers.google.com/workspace/drive/api/reference/rest/v3/about/get) |
| google_compute_engine_ecosystem | Project ID | [Project](https://cloud.google.com/compute/docs/reference/rest/v1/projects/get) |
| google_cloud_storage_ecosystem | Bucket name | [Bucket](https://cloud.google.com/storage/docs/json_api/v1/buckets/get) |
| google_docs_ecosystem | Document ID | [GET method](https://developers.google.com/workspace/docs/api/reference/rest/v1/documents/get) |
| google_sheets_ecosystem | Spreadsheet ID | [GET method](https://developers.google.com/workspace/sheets/api/reference/rest/v4/spreadsheets/get) |
| google_slides_ecosystem | Presentation ID | [GET method](https://developers.google.com/workspace/slides/api/reference/rest/v1/presentations/get) |
| google_forms_ecosystem | Form ID | [GET method](https://developers.google.com/workspace/forms/api/reference/rest/v1/forms/get) |
| google_calendar_ecosystem | Calendar ID or primary | [GET method](https://developers.google.com/workspace/calendar/api/v3/reference/calendars/get) |
| google_tasks_ecosystem | Task list ID | [GET method](https://developers.google.com/workspace/tasks/reference/rest/v1/tasklists/get) |
| google_classroom_ecosystem | Course ID | [GET method](https://developers.google.com/workspace/classroom/reference/rest/v1/courses/get) |
| google_apps_script_ecosystem | Script ID | [GET method](https://developers.google.com/apps-script/api/reference/rest/v1/projects/get) |
| google_bigquery_ecosystem | project/dataset | [GET method](https://cloud.google.com/bigquery/docs/reference/rest/v2/datasets/get) |
| google_pub_sub_ecosystem | project/topic | [GET method](https://cloud.google.com/pubsub/docs/reference/rest/v1/projects.topics/get) |
| google_secret_manager_ecosystem | project/secret (metadata only) | [GET method](https://cloud.google.com/secret-manager/docs/reference/rest/v1/projects.secrets/get) |
| google_cloud_dns_ecosystem | Project ID | [GET method](https://cloud.google.com/dns/docs/reference/rest/v1/projects/get) |
| google_cloud_iam_ecosystem | project/service-account-email | [GET method](https://cloud.google.com/iam/docs/reference/rest/v1/projects.serviceAccounts/get) |
| google_meet_ecosystem | Space ID | [GET method](https://developers.google.com/workspace/meet/api/reference/rest/v2/spaces/get) |
| google_chat_ecosystem | Space ID | [GET method](https://developers.google.com/workspace/chat/api/reference/rest/v1/spaces/get) |
| google_keep_ecosystem | Note ID | [GET method](https://developers.google.com/workspace/keep/api/reference/rest/v1/notes/get) |

Success applies only to that GET. An HTTP failure or malformed response returns false. Unsupported products and invalid inputs raise ValueError. CI uses simulated responses only. Authenticated requests reject redirects. A timeout returns `verified=False` with status code 0 because no HTTP response was received.

## Batch audit

Run `python -m backend.global_ecosystem.google_ecosystem.manager` from the project root for an offline JSON report. It checks every registered package against the [Google Discovery snapshot](google_official_data/google_api_discovery_directory.json). A missing directory match does not rule out an API. The [product index](documentation/README.md) distinguishes documented APIs, Discovery associations and implemented access checks.

The host can opt into selected metadata reads in one call. Supply only authorized callbacks, one per selected slug. The example uses host-provided callables and a spreadsheet ID.

```python
from backend.global_ecosystem.google_ecosystem.manager import get_manager

report = get_manager().audit_all(
    providers={"google_drive_ecosystem": drive_token,
               "google_sheets_ecosystem": sheets_token},
    resources={"google_sheets_ecosystem": spreadsheet_id},
)
```

Missing inputs appear in `missing`. A failed provider does not stop the remaining checks. The report omits IDs supplied as resources, account content, response bodies and credentials. A successful read confirms access only to the requested metadata at the time of the call.
