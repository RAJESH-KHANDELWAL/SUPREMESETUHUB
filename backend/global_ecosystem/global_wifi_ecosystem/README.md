# Legacy WiFi Ecosystem Namespace

This directory is retained only for backward compatibility with the earlier backend-wide namespace.

## Canonical location
The active WiFi domain is now:

`backend/wifi/global_ecosystem/global_wifi_ecosystem/`

Its dedicated supporting ecosystems are:
- `backend/core/global_ecosystem/global_core_ecosystem/global_wifi_core_ecosystem/`
- `backend/engine/global_ecosystem/global_engine_ecosystem/global_wifi_engine_ecosystem/`
- `backend/config/global_ecosystem/global_config_ecosystem/global_wifi_config_ecosystem/`
- `backend/provider/global_ecosystem/global_provider_ecosystem/wifi/global_ecosystem/global_wifi_provider_ecosystem/`

Do not add new WiFi implementation files here. Keep this namespace only until imports and references have been audited for a safe migration.

No live WiFi scanning, credential retrieval, device control or router integration is implemented or claimed by this legacy namespace.
