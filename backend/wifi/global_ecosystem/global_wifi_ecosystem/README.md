# Global WiFi Ecosystem

**Canonical path:** `backend/wifi/global_ecosystem/global_wifi_ecosystem/`

## Purpose
Top-level WiFi domain: composes Core, Engine, Config and Provider capabilities into one governed WiFi system.

## Responsibilities
- `discovery/`
- `scanning/`
- `connection/`
- `authentication/`
- `security/`
- `device_management/`
- `router_management/`
- `hotspot_management/`
- `qr_code_sharing/`
- `monitoring/`
- `diagnostics/`
- `automation/`
- `backup/`
- `api/`
- `adapters/`
- `governance/`

## Runtime boundary
This package provides the WiFi architecture, catalogs and contracts. It does not claim live WiFi scanning, password extraction, device control or router integration until a permitted device agent/provider adapter is implemented and verified.

## Security rules
- Operate only on networks and devices the operator owns or is explicitly authorized to manage.
- Never commit WiFi passwords, tokens, private keys or other credentials.
- Store secrets in an approved secret manager; configuration files may contain secret references only.
- Provider support must be marked verified only after official documentation review and integration tests.

## Implementation status
Architecture scaffold and catalog/manager baseline. Live provider integrations and hardware execution are not yet verified.
