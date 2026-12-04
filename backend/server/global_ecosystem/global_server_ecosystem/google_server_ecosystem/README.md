# GOOGLE SERVER ECOSYSTEM

**Canonical SERVER provider namespace:** `backend/server/global_ecosystem/global_server_ecosystem/google_server_ecosystem/`

## Scope and inventory

This provider root currently contains **66 direct Google-prefixed Server ecosystem folders**. The Python and PHP managers dynamically discover every direct folder matching `google_*_server_ecosystem`; they no longer rely on the outdated fixed list of nine families.

These folders are repository-defined service/server views. Their presence does not establish that Google sells a dedicated server product for each Google app, nor does it prove any live server, deployment, endpoint, cloud resource or provider connection. Product names mapped into this layer are inventory namespaces until an official technical source supports a server-specific mapping.

Each product namespace is expected to contain `README.md`, `catalog_scope.json`, `manager.py`, `manager.php` and `test_manager.py`. The root manager reports discovered folder count and non-live status. It does not provision resources or deploy workloads.

## Server responsibilities

Hosting/runtime infrastructure, deployment boundaries, network exposure, load balancing, edge delivery, server operations, observability, access control, backups and recovery. Map a Google Cloud service into this layer only where Google documents the relevant server/hosting/operations capability.

## Relationship to Google Cloud

The dedicated provider catalogue is maintained under `backend/cloud/global_ecosystem/global_cloud_ecosystem/google_cloud/`. This SERVER layer references only the hosting/deployment/operations view; it does not replace the full Google Cloud product catalogue.
