# GOOGLE CLOUD SERVER ECOSYSTEM

Canonical provider namespace for Google Cloud within SUPREMESETUHUB GLOBAL SERVER.

- Provider identity: `google`
- Existing adapter compatibility package: `../google_server/`
- Service-family namespaces are catalog/contract boundaries, not proof of provider support or live connectivity.
- Provider-specific handlers must be explicitly configured and validate provider capabilities, credentials, authorization, and operation payloads.

## Service-family namespaces

- `google_vpn_server_ecosystem/` — VPN SERVER (vpn-server)
- `google_vps_server_ecosystem/` — VPS SERVER (vps-server)
- `google_cloud_server_ecosystem/` — CLOUD SERVER (cloud-server)
- `google_web_server_ecosystem/` — WEB SERVER (web-server)
- `google_cloud_web_server_ecosystem/` — CLOUD WEB SERVER (cloud-web-server)
- `google_dedicated_server_ecosystem/` — DEDICATED SERVER (dedicated-server)
- `google_edge_server_ecosystem/` — EDGE SERVER (edge-server)
- `google_application_server_ecosystem/` — APPLICATION SERVER (application-server)
- `google_database_server_ecosystem/` — DATABASE SERVER (database-server)


## Provider manager

- `manager.py` — read-only Python index of the nine existing server-family namespaces.
- `manager.php` — PHP metadata facade with the same family inventory and status boundary.
- `test_manager.py` — offline checks for family uniqueness, filesystem mapping and non-live status.

The managers only inspect local namespace metadata. They do not provision Google Cloud resources, deploy servers, authenticate, or assert that a service is reachable.
