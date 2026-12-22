# GLOBAL INFRASTRUCTURE ECOSYSTEM

Canonical ownership for Infrastructure control-plane modules and 21 infrastructure service domains.

## Canonical modules
The canonical implementations are stored under `modules/`:
- `controller.py`
- `repository.py`
- `service.py`
- `hostinger_catalog.py`

`backend/infrastructure/controller.py`, `repository.py` and `service.py` are thin compatibility shims that preserve legacy imports. `hostinger_catalog.py` has one canonical implementation in `modules/`; there is deliberately no root-level compatibility shim. The module registry in `modules/__init__.py` points directly to canonical implementations and separately registered provider adapters.

## 21 infrastructure service domains
All 21 service-domain folders live directly inside this ecosystem root. There is no intermediate `domains/` wrapper:
- `backup/`, `billing/`, `content_delivery_network/`, `containers/`, `database/`, `domain_name_system/`, `domains/`
- `email/`, `firewall/`, `file_transfer_protocol/`, `hosting/`, `ip_address_management/`, `load_balancer/`, `model/`
- `monitoring/`, `network/`, `object_storage/`, `security/`, `server/`, `transport_layer_security/`, `storage/`

Most service domains expose `controller.py`, `model.py`, and `service.py`. The structural manager validates each domain against its declared file contract in `structure.py`.

## Platform and continuity ecosystem adapters
These 15 nested ecosystem packages are registered separately from the 21 service-domain count:
- `android/`, `ios/`, `operating_system/`
- `backup/`, `rebackup/`, `recovery/`, `rerecovery/`
- `database/`, `redatabase/`, `history/`, `rehistory/`
- `storage/`, `restorage/`, `sync/`, `resync/`

Each uses the canonical pattern:
`<domain>/global_ecosystem/global_<domain>_ecosystem/`

Android and iOS (iPhone Operating System) expose metadata-only platform contracts. In documentation and display names, expand iOS as “iPhone Operating System”; keep the established technical folder identifiers `ios/` and `global_ios_ecosystem/` unchanged. Device discovery, remote management, build signing, and provider operations remain disabled until implemented and verified.

## Full technical names for platform and service paths
The following full names are used as canonical folder and package identifiers. Legacy protocol terms may still appear in database schemas or compatibility-facing class names; those are not alternate canonical folder paths.

| Canonical technical identifier | Full name |
|---|---|
| `content_delivery_network` | Content Delivery Network |
| `domain_name_system` | Domain Name System |
| `file_transfer_protocol` | File Transfer Protocol |
| `ip_address_management` | IP Address Management |
| `transport_layer_security` | Transport Layer Security (TLS; modern replacement for legacy SSL naming) |
| `operating_system` | Operating System |
| `ios` | iPhone Operating System (established product name: iOS) |
| `api` | Application Programming Interface |

Other labels such as `sync` (synchronization), `resync` (resynchronization), `rebackup` (repeat/recovery backup), and `redatabase` (database reinitialization/recovery domain label) are descriptive identifiers rather than standard acronyms. Keep their exact meaning tied to their implementation documentation; do not infer additional runtime capability from the name alone.

## Intentional domain boundaries
- `database/` exposes a read-only Infrastructure controller and typed health-check contracts. Actual persistence and database ownership remain in `backend/database/`; Infrastructure does not create a second database engine or own migrations.
- `file_transfer_protocol/` exposes a read-only controller over named FTPS profiles. The `FtpProfile` model remains defined in `profiles.py` and is re-exported from `model.py`. No upload, delete, rename, or permission-changing methods are exposed.
- `model/` is a resource catalogue domain with `resource.py`, not a CRUD service domain.
- `server/` remains a reserved ecosystem package; the server runtime is owned by `backend/server/`.

## Supporting structure
- `integrations/`: CORE and Global CORE integration entry points.
- `structure.py`: canonical ownership and package path registry.
- `manager.py` / `manager.php`: structural domain health checks.
- Hostinger API and NSFWinfra provider adapters are owned by `backend/global_ecosystem/` in `global_hosting_ecosystem/` and `nsfwinfra_ecosystem/`; this infrastructure ecosystem references them through the provider module registry.

## Cross-layer boundaries
CORE stays in `backend/core/`; database persistence in `backend/database/`; storage runtime in `backend/storage/`; server ecosystem in `backend/server/`; provider execution in ENGINE; HTTP orchestration in API.

A catalog or manager result is not evidence of live provider connectivity. Live provider operations require documented APIs, credentials managed outside source, scoped authorization, audit logging, tests and verified connectivity.
