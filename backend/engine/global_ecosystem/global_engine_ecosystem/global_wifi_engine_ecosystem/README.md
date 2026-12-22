# Global WiFi Engine Ecosystem

**Canonical path:** `backend/engine/global_ecosystem/global_engine_ecosystem/global_wifi_engine_ecosystem/`

## Purpose
Owns execution planning and adapter-driven network operations. Actual device operations require an authorized local agent and supported OS APIs.

## Responsibilities
- `discovery/`
- `scanning/`
- `connection/`
- `disconnection/`
- `network_selection/`
- `operation_dispatch/`
- `monitoring/`
- `diagnostics/`
- `automation/`

## Runtime boundary
This package provides the WiFi architecture, catalogs and contracts. It does not claim live WiFi scanning, password extraction, device control or router integration until a permitted device agent/provider adapter is implemented and verified.

## Security rules
- Operate only on networks and devices the operator owns or is explicitly authorized to manage.
- Never commit WiFi passwords, tokens, private keys or other credentials.
- Store secrets in an approved secret manager; configuration files may contain secret references only.
- Provider support must be marked verified only after official documentation review and integration tests.

## Implementation status
Architecture scaffold and catalog/manager baseline. Live provider integrations and hardware execution are not yet verified.
