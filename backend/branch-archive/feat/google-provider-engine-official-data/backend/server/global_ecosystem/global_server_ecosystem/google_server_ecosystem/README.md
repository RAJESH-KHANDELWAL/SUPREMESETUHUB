# GOOGLE SERVER ECOSYSTEM

**Canonical SERVER provider namespace:** `backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/`

## Product index

- `product_ecosystem_index.json` — normalized index of the 66 actual SERVER product namespace folders.
- `product_catalog.py` — read-only product lookup and listing.
- `official_catalog/README.md` — official-source and evidence rules.
- `manager.py` / `manager.php` — local inventory interfaces.
- `test_product_catalog.py`, `test_manager.py`, `test.py` — offline checks.

The index compares product names against Google's public product directory (76 names in the CORE snapshot). A directory match confirms product identity only, not a SERVER-specific technical mapping. The current index marks all SERVER technical mappings as `NOT_YET_VERIFIED`.

## Scope and classification

This is a repository-defined SERVER view, not a Google-published taxonomy. The presence of a folder does not establish that Google sells a dedicated server product for each app, or prove a live server, deployment, endpoint, cloud resource or provider connection.

## Server responsibilities

Hosting/runtime infrastructure, deployment boundaries, network exposure, load balancing, edge delivery, server operations, observability, access control, backups and recovery. Map a Google Cloud service into this layer only where Google documents the relevant capability.

## Relationship to Google Cloud

The dedicated provider catalogue is maintained under `backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud_ecosystem/`. This SERVER layer references only the hosting/deployment/operations view; it does not replace the full Google Cloud product catalogue.

## Namespace validation contract

Each direct `google_*_server_ecosystem` folder includes an offline `test.py` that checks its local `catalog_scope.json` evidence and explicit mapping status. These tests do not contact Google services or claim a live server deployment.

Run the structural audit from this directory:

```bash
python structure_audit.py
python -m unittest test_structure.py
```
