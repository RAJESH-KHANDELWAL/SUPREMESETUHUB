# Global WiFi Ecosystem

**Canonical path:** `backend/wifi/global_ecosystem/global_wifi_ecosystem/`

## Purpose
Top-level WiFi domain: composes the dedicated WiFi Core, Engine, Config and Provider ecosystems into one governed WiFi system.

## Connected Backend ecosystems

- **WiFi main:** `backend/wifi/global_ecosystem/global_wifi_ecosystem/`
- **WiFi Core:** `backend/core/global_ecosystem/global_core_ecosystem/global_wifi_core_ecosystem/`
- **WiFi Engine:** `backend/engine/global_ecosystem/global_engine_ecosystem/global_wifi_engine_ecosystem/`
- **WiFi Config:** `backend/config/global_ecosystem/global_config_ecosystem/global_wifi_config_ecosystem/`
- **WiFi Provider:** `backend/provider/global_ecosystem/global_provider_ecosystem/global_wifi_provider_ecosystem/`

Core, Engine and Config each contain their own WiFi-specific ecosystem under the corresponding shared Backend ecosystem. Provider contains its WiFi-specific ecosystem directly under the shared Backend Provider ecosystem. These are separate domain boundaries; do not create duplicate WiFi ecosystems elsewhere.

## WiFi responsibilities

- `discovery/` — discover networks visible to an authorized device.
- `scanning/` — collect permitted network and signal metadata.
- `connection/` — connect/disconnect through supported OS interfaces.
- `authentication/` — manage authorized authentication flows.
- `security/` — enforce secure configuration and access policies.
- `device_management/` — register and manage authorized devices.
- `router_management/` — manage compatible routers with owner authorization.
- `hotspot_management/` — manage permitted hotspot settings.
- `qr_code_sharing/` — create shareable network QR codes without exposing credentials in source.
- `monitoring/` — observe connection state, signal and usage where APIs permit.
- `diagnostics/` — diagnose connectivity and configuration faults.
- `automation/` — execute explicitly authorized, policy-checked tasks.
- `backup/` — back up non-secret configuration and secret references.
- `api/` — expose stable service contracts.
- `adapters/` — bridge supported operating systems and provider interfaces.
- `governance/` — permissions, audit records and lifecycle rules.

## Runtime boundary
This package provides the WiFi architecture, catalogs and contracts. It does not claim live WiFi scanning, password extraction, device control or router integration until a permitted device agent/provider adapter is implemented and verified.

## Security rules
- Operate only on networks and devices the operator owns or is explicitly authorized to manage.
- Never commit WiFi passwords, tokens, private keys or other credentials.
- Store secrets in an approved secret manager; configuration files may contain secret references only.
- Provider support must be marked verified only after official documentation review and integration tests.

## Implementation status
Architecture scaffold and catalog/manager baseline. Live provider integrations and hardware execution are not yet verified.
