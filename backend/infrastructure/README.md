# SUPREMESETUHUB Backend Infrastructure

## Ownership and alignment

The Repository Root Infrastructure contract is the shared architecture authority:

- Parent contract: `infrastructure/architecture_contract.json`
- Backend contract: `backend/infrastructure/architecture_contract.json`
- Backend owner: backend-side infrastructure execution, runtime adapters, server/network operations, hosting integrations, storage/database infrastructure, backup/recovery, security, monitoring and deployment support.

Root Infrastructure defines shared contracts and cross-layer coordination. Backend Infrastructure owns backend execution and provider adapters. It must not duplicate the Root contract or claim live connectivity from structural checks.

## Canonical backend modules

The canonical implementation modules are maintained under:

`backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/modules/`

- `controller.py`
- `repository.py`
- `service.py`
- `hostinger_catalog.py`

The root-level `controller.py`, `repository.py` and `service.py` remain compatibility shims. Do not create a second implementation in those files.

## Six direct Infrastructure connections

Each direction has one same-named Python checker and one same-named PHP checker.

| Direction | Folder |
|---|---|
| Backend → Root | `backend_infrastructure_to_root_infrastructure_connected/` |
| Root → Backend | `root_infrastructure_to_backend_infrastructure_connected/` |
| Frontend → Root | `frontend_infrastructure_to_root_infrastructure_connected/` |
| Root → Frontend | `root_infrastructure_to_frontend_infrastructure_connected/` |
| Backend → Frontend | `backend_infrastructure_to_frontend_infrastructure_connected/` |
| Frontend → Backend | `frontend_infrastructure_to_backend_infrastructure_connected/` |

The separate `backend_infrastructure_to_frontend_foundation_connected/` folder is a cross-layer Foundation connector, not one of the six Infrastructure-to-Infrastructure directions. It is retained and excluded from the six-connection count.

## Language ownership

The repository language roots are `py/` and `php/`; the backend language roots are `backend/py/` and `backend/php/`. Python and PHP files must remain in their respective language paths. The direct Infrastructure connection folders retain their established paired `.py` and `.php` checkers for parity with Repository Root Infrastructure.

The nested `backend/infrastructure/py/` and `backend/infrastructure/php/` trees are legacy duplicates under review; they are not canonical language roots. They are intentionally not used by the Infrastructure manager.

## Global Infrastructure Ecosystem

The backend-owned implementation is maintained under:

`backend/infrastructure/global_ecosystem/global_infrastructure_ecosystem/`

It contains the domain packages, ecosystem integrations, catalogs, schemas, managers and canonical modules. Root Global Infrastructure remains the shared structural layer; backend-specific runtime implementation is not copied into the root.

## Managers and validation

Python and PHP managers check the same structural contract, all six direct connection folders and their paired files, canonical modules, parent Root Infrastructure managers, language roots and Global Infrastructure entry managers.

Run from the repository root:

```bash
python -m backend.infrastructure.manager
php backend/infrastructure/manager.php
```

A successful structural report does not prove provider authentication, live network connectivity, deployment success or runtime health. Provider operations remain disabled by default. Never commit credentials, tokens, private keys or customer data.
