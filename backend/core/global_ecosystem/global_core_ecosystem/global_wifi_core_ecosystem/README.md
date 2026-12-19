# Global WiFi Core Ecosystem

**Canonical path:** `backend/core/global_ecosystem/global_core_ecosystem/global_wifi_core_ecosystem/`

## Purpose
Owns WiFi domain contracts, lifecycle coordination, capability registry, policy boundaries and orchestration interfaces.

## Responsibilities
- `control/`
- `coordination/`
- `contracts/`
- `registry/`
- `lifecycle/`
- `governance/`
- `service_interfaces/`

## Runtime boundary
This package provides the WiFi architecture, catalogs and contracts. It does not claim live WiFi scanning, password extraction, device control or router integration until a permitted device agent/provider adapter is implemented and verified.

## Security rules
- Operate only on networks and devices the operator owns or is explicitly authorized to manage.
- Never commit WiFi passwords, tokens, private keys or other credentials.
- Store secrets in an approved secret manager; configuration files may contain secret references only.
- Provider support must be marked verified only after official documentation review and integration tests.

## Implementation status
Architecture scaffold and catalog/manager baseline. Live provider integrations and hardware execution are not yet verified.
