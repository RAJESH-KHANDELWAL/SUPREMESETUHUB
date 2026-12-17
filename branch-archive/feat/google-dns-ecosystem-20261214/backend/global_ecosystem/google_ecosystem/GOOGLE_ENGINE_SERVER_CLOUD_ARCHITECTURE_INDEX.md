# Google ENGINE, SERVER and CLOUD — Architecture Index

Updated: 2026-12-04

This index connects the three canonical implementation roots and explains why their inventory sizes must not be treated as Google's official product counts.

## Canonical architecture documents

| Layer | Canonical root | Architecture document |
|---|---|---|
| ENGINE | `backend/engine/global_ecosystem/global_engine_ecosystem/google_engine_ecosystem/` | `architecture/README.md` |
| SERVER | `backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/` | `architecture/README.md` |
| CLOUD | `backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/` | `architecture/README.md` |

## What each layer covers

### ENGINE
Product adapters, documented APIs and SDKs, request execution, orchestration, dispatch, event/job processing, state boundaries, authentication scopes, quotas, retries, idempotency, compatibility, observability, security and test strategy.

### SERVER
Managed application runtimes, compute, containers, serverless execution, virtual machines where documented, API serving, networking, deployment, scaling, backups, disaster recovery, SLOs, IAM, audit, compliance and cost controls. A product folder does not prove that Google offers a dedicated server/VPS for that product.

### CLOUD
Google Cloud compute, storage, databases, networking, analytics, AI/ML, security, developer tools, operations, migration and hybrid/multicloud. Each catalog record must distinguish product, API, tool, feature and solution, and include lifecycle, official documentation, pricing/SLA/region evidence where applicable.

## Evidence and count semantics

- ENGINE and SERVER folder counts are repository namespace counts, not official Google product counts.
- CLOUD's 188-entry snapshot is a documentation-reference inventory across 14 categories. It is not the same as Google's separate commercial product-directory headline of 150+ products.
- CORE/API/ENGINE/SERVER/STORAGE/DATABASE/CLOUD are repository-defined mapping layers, not a Google-published taxonomy.
- Google-owned primary sources are mandatory for official product claims. Record source URL, title, retrieval date, lifecycle status and verification note.
- Never inflate counts with invented Google products, undocumented internal engines, or unsupported dedicated-server claims.

## Required implementation maturity

Each product namespace should progressively include:
1. `README.md` — purpose, boundaries, usage and evidence.
2. `catalog_scope.json` — machine-readable scope and status.
3. `manager.py` and `manager.php` — metadata/status interfaces; no implicit live mutations.
4. `test_manager.py` or the layer's established test entrypoint — offline contract tests.
5. Product-specific schemas, source evidence, API/SDK contracts, operational controls and integration tests only when justified by official documentation.

## Operational safety

All live API calls, cloud provisioning, billing changes, production deployments and destructive actions must be explicit opt-in operations with credentials supplied securely outside the repository. Default tests and managers must remain offline/read-only.
