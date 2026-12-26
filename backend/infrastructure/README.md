# SUPREMESETUHUB Backend Infrastructure

## Canonical ownership
The canonical Infrastructure control-plane implementation is owned by:

`backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/modules/`

Canonical modules:
- `controller.py` — resource controller
- `repository.py` — database-backed infrastructure resource repository
- `service.py` — validation and resource service layer
- `hostinger_catalog.py` — Hostinger service catalog/readiness metadata

The root-level `controller.py`, `repository.py` and `service.py` files are thin compatibility shims. `hostinger_catalog.py` has one canonical implementation under the modules directory.

## Six direct Infrastructure connections
Each direction has a same-named `.py` and `.php` structural checker.

| Direction | Folder |
|---|---|
| Backend → Root | `backend_infrastructure_to_root_infrastructure_connected/` |
| Root → Backend | `root_infrastructure_to_backend_infrastructure_connected/` |
| Frontend → Root | `frontend_infrastructure_to_root_infrastructure_connected/` |
| Root → Frontend | `root_infrastructure_to_frontend_infrastructure_connected/` |
| Backend → Frontend | `backend_infrastructure_to_frontend_infrastructure_connected/` |
| Frontend → Backend | `frontend_infrastructure_to_backend_infrastructure_connected/` |

The separate `backend_infrastructure_to_frontend_foundation_connected/` directory is a cross-layer Foundation connector, not one of these six Infrastructure-to-Infrastructure connections. It is retained and excluded from the six-connection count.

## Other ecosystem modules
- `backend/global_ecosystem/global_hosting_ecosystem/hostinger_api.py`: read-only Hostinger inventory API client.
- `backend/global_ecosystem/nsfwinfra_ecosystem/nsfwinfra.py`: NSFWInfra API helper; connection is not verified.
- `global_ecosystem/global_infrastructure_ecosystem/`: 21 domain packages, ecosystem support modules, integrations, catalog, managers and structure metadata.

## Managers
Python and PHP managers verify canonical modules, compatibility entry points, Backend Global Ecosystem helper files, all six direct connection folders and their twelve files, and the domain structure. Structural health does not prove runtime tests or provider connectivity.

Run from the repository root:
```bash
python -m backend.infrastructure.manager
php backend/infrastructure/manager.php
```

## Cross-layer ownership
- CORE and identity/policy: `backend.core`
- Global Ecosystem root: `backend.global_ecosystem`
- Database persistence: `backend.database`
- Storage runtime: `backend.storage`
- Server ecosystem: `backend.server.global_ecosystem.global_server_ecosystem`
- HTTP orchestration: `backend.api`
- Executable provider operations: `backend.engine`

Catalog entries do not prove provider connectivity. Live provider operations require supported APIs, configured credentials, scoped authorization, audit logging, tests and verified connectivity. Never commit credentials, tokens, private keys or customer data.
